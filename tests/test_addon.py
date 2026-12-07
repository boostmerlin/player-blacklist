"""Run with Python and lupa (Lua 5.1); no game or saved variables are modified."""
import argparse
import re
import sys
import unittest
from pathlib import Path

WORK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WORK / '.test-deps'))
from lupa.lua51 import LuaRuntime

parser = argparse.ArgumentParser(add_help=False)
parser.add_argument('--addon', type=Path, default=WORK / 'ListaNegra')
options, remaining = parser.parse_known_args()
ROOT = options.addon


def runtime(locale=b'enUS', unicode_case=False):
    lua = LuaRuntime(encoding=None, unpack_returned_tuples=True)
    lua.globals()[b'GetLocale'] = lambda: locale
    if unicode_case:
        # Model the client's UTF-8-aware casing boundary. Dropping an incomplete
        # leading character reproduces the invalid continuation bytes in the save.
        lua.globals()[b'string'][b'upper'] = lambda s: s.decode('utf-8', 'ignore').upper().encode('utf-8')
        lua.globals()[b'string'][b'lower'] = lambda s: s.decode('utf-8', 'ignore').lower().encode('utf-8')
    return lua, lua.table()


def load(lua, ns, relative):
    return lua.execute((ROOT / relative).read_bytes(), b'ListaNegra', ns)


def app_fixture(unicode_case=True):
    lua, ns = runtime(unicode_case=unicode_case)
    for relative in ['Domain/Names.lua', 'Domain/Catalog.lua', 'Domain/Entry.lua',
                     'Domain/Blacklist.lua', 'Domain/AlertPolicy.lua',
                     'Domain/KillerGuess.lua', 'Domain/Settings.lua',
                     'Application/Ports.lua', 'Application/App.lua']:
        load(lua, ns, relative)
    app = lua.execute(b'''
        local ns = ...
        local ports, db = {}, {}
        for port, methods in pairs(ns.Ports.CONTRACT) do
            ports[port] = {}
            for _, method in ipairs(methods) do
                ports[port][method] = function() error("unexpected port call") end
            end
        end
        local noop = function() end
        ports.store.load = function() return db end
        ports.clock.epoch = function() return 1800000000 end
        ports.clock.now = function() return 100 end
        ports.player.name = function() return "Self" end
        ports.player.realm = function() return "TestRealm" end
        ports.plates.clearAll, ports.plates.each = noop, noop
        ports.events.publish, ports.notices.notify = noop, noop
        return ns.App.new(ports):start()
    ''', ns)
    return lua, ns, app


class NamesTests(unittest.TestCase):
    def test_full_name_accepts_spaces_and_existing_hyphen_format(self):
        lua, ns, app = app_fixture()
        cases = [
            ('明月 枕星眠', '明月', '枕星眠'),
            ('  明月   枕星眠  ', '明月', '枕星眠'),
            ('明月\t枕星眠', '明月', '枕星眠'),
            ('\u3000明月\u3000枕星眠\u3000', '明月', '枕星眠'),
            ('明月\u00a0枕星眠', '明月', '枕星眠'),
            ('明月-枕星眠', '明月', '枕星眠'),
            ('明月 - 枕星眠', '明月', '枕星眠'),
            ('明月', '明月', None),
            ('Pepe-Aerie Peak', 'Pepe', 'Aerie Peak'),
            ('Pepe Aerie Peak', 'Pepe', 'Aerie Peak'),
            ('Pepe Realm-One', 'Pepe', 'Realm-One'),
            ('   ', '', None),
        ]
        for typed, first, second in cases:
            with self.subTest(typed=typed):
                self.assertEqual(app[b'parseName'](app, typed.encode(), True),
                                 (first.encode(), second.encode() if second else None))

    def test_space_added_player_matches_invite_and_keeps_second_name_distinct(self):
        lua, ns, app = app_fixture()
        name, second = app[b'parseName'](app, '明月 枕星眠'.encode(), True)
        app[b'add'](app, b'grupo', name, second, lua.table())
        alerts = lua.table()
        app[b'p'][b'alerts'][b'alert'] = lua.eval(b'''function(out)
            return function(id, entry, kind) out[#out+1] = {id=id, name=entry.name, kind=kind} end
        end''')(alerts)
        app[b'inviteReceived'](app, '明月'.encode(), '另一个次名'.encode())
        self.assertEqual(len(alerts), 0)
        app[b'inviteReceived'](app, '明月'.encode(), '枕星眠'.encode())
        self.assertEqual(len(alerts), 1)
        self.assertEqual(alerts[1][b'name'], '明月'.encode())
        self.assertEqual(alerts[1][b'kind'], b'invited')
        # Both spellings address the same stored person, including removal.
        app[b'removeByName'](app, b'grupo', '明月 枕星眠'.encode())
        self.assertEqual(app[b'count'](app, b'grupo'), 0)

    def test_legacy_space_entry_is_repaired_on_load_without_losing_note(self):
        lua, ns, app = app_fixture()
        entry, old_key = app[b'add'](app, b'grupo', '明月 枕星眠'.encode(), None,
                                   lua.table_from({b'reason': '原备注'.encode()}))
        entry[b'kills'], entry[b'seen'] = 2, 3
        app[b'db'][b'keyVersion'] = 2
        app[b'start'](app)
        found = app[b'find'](app, b'grupo', '明月'.encode(), '枕星眠'.encode(), None)
        self.assertIsNotNone(found)
        saved, new_key = found
        self.assertEqual(new_key, '明月-枕星眠'.encode())
        self.assertEqual(saved[b'name'], '明月'.encode())
        self.assertEqual(saved[b'realm'], '枕星眠'.encode())
        self.assertEqual(saved[b'reason'], '原备注'.encode())
        self.assertEqual((saved[b'kills'], saved[b'seen']), (2, 3))
        self.assertIsNone(app[b'entry'](app, b'grupo', old_key))
        app[b'start'](app)
        self.assertEqual(app[b'count'](app, b'grupo'), 1)

    def test_legacy_repair_keeps_conflicting_records_and_corrupted_names(self):
        lua, ns, app = app_fixture()
        old, old_key = app[b'add'](app, b'grupo', '明月 枕星眠'.encode(), None,
                                 lua.table_from({b'reason': '旧备注'.encode()}))
        new, new_key = app[b'add'](app, b'grupo', '明月'.encode(), '枕星眠'.encode(),
                                 lua.table_from({b'reason': '新备注'.encode()}))
        damaged_name = b'\xa3\x8e' + '入弦 枕星眠'.encode()
        damaged, damaged_key = app[b'add'](app, b'grupo', damaged_name, None, lua.table())
        app[b'db'][b'keyVersion'] = 2
        app[b'start'](app)
        self.assertEqual(app[b'count'](app, b'grupo'), 3)
        self.assertEqual(app[b'entry'](app, b'grupo', old_key)[b'reason'], '旧备注'.encode())
        self.assertEqual(app[b'entry'](app, b'grupo', new_key)[b'reason'], '新备注'.encode())
        self.assertEqual(app[b'entry'](app, b'grupo', damaged_key)[b'name'], damaged_name)

    def test_chinese_manual_save_remains_findable_by_original_name(self):
        lua, ns, app = app_fixture()
        name, realm = app[b'parseName'](app, '  明月入弦-测试服  '.encode(), True)
        self.assertEqual(name, '明月入弦'.encode())
        self.assertEqual(realm, '测试服'.encode())
        entry, key = app[b'add'](app, b'grupo', name, realm,
                                lua.table_from({b'reason': '黑装备'.encode(), b'exact': True}))
        self.assertEqual(entry[b'name'], '明月入弦'.encode())
        self.assertEqual(key, '明月入弦-测试服'.encode())
        found, found_key = app[b'find'](app, b'grupo', '明月入弦'.encode(), '测试服'.encode(), None)
        self.assertEqual(found_key, key)
        self.assertEqual(found[b'reason'], '黑装备'.encode())

    def test_complete_multibyte_first_character(self):
        for unicode_case in (False, True):
            lua, ns = runtime(unicode_case=unicode_case)
            load(lua, ns, 'Domain/Names.lua')
            pretty = ns[b'Domain'][b'Names'][b'pretty']
            for value, expected in [('明月', '明月'), ('中', '中'), ('𠮷野', '𠮷野'),
                                    ('한글', '한글'), ('PEPE', 'Pepe'), ('álvaro', 'Álvaro'),
                                    ('ÉLODIE', 'Élodie'), ('ñandú', 'Ñandú'), ('', '')]:
                with self.subTest(value=value, unicode_case=unicode_case):
                    self.assertEqual(pretty(value.encode()), expected.encode())

    def test_chinese_existing_key_and_note_stay_unchanged(self):
        lua, ns, app = app_fixture()
        entry, key = app[b'add'](app, b'pvp', '中文名字'.encode(), '测试服'.encode(), lua.table())
        name, realm = app[b'parseName'](app, '中文名字-测试服'.encode(), True)
        app[b'add'](app, b'pvp', name, realm, lua.table_from({b'reason': '守尸'.encode()}))
        self.assertEqual(app[b'count'](app, b'pvp'), 1)
        self.assertEqual(entry[b'name'], '中文名字'.encode())
        self.assertEqual(entry[b'reason'], '守尸'.encode())


class LocaleTests(unittest.TestCase):
    def translations(self, locale):
        lua, ns = runtime(locale)
        toc = (ROOT / 'ListaNegra.toc').read_text(encoding='utf-8')
        for line in toc.splitlines():
            if line.startswith('Locales\\'):
                load(lua, ns, line.replace('\\', '/'))
        return lua, ns

    def test_all_visible_keys_have_translation_and_valid_placeholders(self):
        lua, ns = self.translations(b'zhCN')
        keys = set()
        for path in ROOT.rglob('*.lua'):
            if 'Locales' not in path.parts:
                for literal in re.findall(r'L\[("(?:\\.|[^"\\])*")\]', path.read_text(encoding='utf-8')):
                    keys.add(lua.eval(literal.encode('utf-8')))
        rawget = lua.eval(b'rawget')
        placeholders = re.compile(rb'%(?:[-+ #0]*\d*(?:\.\d+)?)[cdiouxXeEfgGqs]')
        for key in sorted(keys):
            with self.subTest(key=key.decode()):
                value = rawget(ns[b'L'], key)
                self.assertIsNotNone(value, 'missing Chinese translation')
                self.assertTrue(value.decode('utf-8'))
                if key != b'%b %d, %Y':  # date() directives can be reordered
                    self.assertEqual(placeholders.findall(value), placeholders.findall(key))

    def test_english_and_spanish_are_preserved(self):
        for locale, expected in [(b'enUS', b'Save'), (b'esES', b'Guardar'), (b'esMX', b'Guardar')]:
            _, ns = self.translations(locale)
            self.assertEqual(ns[b'L'][b'Save'], expected)

    def test_every_lua_file_compiles_in_lua51(self):
        lua, _ = runtime()
        compiler = lua.eval(b'function(source, name) local f,e=loadstring(source,name); return f~=nil,e end')
        for path in ROOT.rglob('*.lua'):
            with self.subTest(path=path.relative_to(ROOT)):
                path.read_bytes().decode('utf-8')
                ok, error = compiler(path.read_bytes(), str(path.relative_to(ROOT)).encode())
                self.assertTrue(ok, error)


class ListSearchTests(unittest.TestCase):
    def test_pasted_full_name_search_retains_partial_names_and_reason_search(self):
        lua, ns, app = app_fixture()
        app[b'add'](app, b'pvp', '明月'.encode(), '枕星眠'.encode(),
                    lua.table_from({b'reason': '任务 偷袭'.encode()}))
        app[b'add'](app, b'pvp', '明月'.encode(), '另一个次名'.encode(), lua.table())
        ns[b'app'] = app
        ns[b'UI'] = lua.table_from({b'C': lua.table()})
        ns[b'onLoad'] = lambda callback: None
        load(lua, ns, 'Locales/Locale.lua')
        load(lua, ns, 'Adapters/Text.lua')
        load(lua, ns, 'UI/ListPage.lua')
        # Exercise the real row-filtering closure without emulating WoW frames.
        search = lua.execute(b'''
            local ns = ...
            local function upvalue(fn, wanted)
                for i = 1, 100 do
                    local name, value = debug.getupvalue(fn, i)
                    if not name then break end
                    if name == wanted then return value, i end
                end
                error("missing upvalue: " .. wanted)
            end
            local entries = upvalue(ns.UI.ListPage.refresh, "entries")
            local _, filterIndex = upvalue(entries, "filter")
            return function(text)
                debug.setupvalue(entries, filterIndex, text)
                return entries()
            end
        ''', ns)
        for query, count in [('明月 枕星眠', 1), ('明月-枕星眠', 1),
                             ('明月\u3000枕星眠', 1), ('明月', 2),
                             ('任务 偷袭', 1), ('明月 不同次名', 0)]:
            with self.subTest(query=query):
                results = search(query.encode())
                self.assertEqual(len(results), count)
                if count == 1:
                    self.assertEqual(results[1][b'e'][b'realm'], '枕星眠'.encode())


if __name__ == '__main__':
    unittest.main(argv=[sys.argv[0]] + remaining)
