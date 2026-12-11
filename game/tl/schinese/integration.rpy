# 简体中文预览使用游戏自带的英语文本补齐尚未翻译的条目。
init 990 python:
    _zh_language = "schinese"
    _zh_font = "tl/schinese/NotoSansCJKsc-Regular.otf"
    _zh_translator = renpy.game.script.translator

    for (_zh_id, _zh_source_language), _zh_block in list(_zh_translator.language_translates.items()):
        if _zh_source_language == "english":
            _zh_translator.language_translates.setdefault((_zh_id, _zh_language), _zh_block)

    for _zh_source, _zh_value in _zh_translator.strings["english"].translations.items():
        _zh_translator.strings[_zh_language].translations.setdefault(_zh_source, _zh_value)

    def _zh_add_language_to_english_branch(entries):
        english_condition = '_preferences.language == "english"'
        return [
            ('_preferences.language in ("english", "schinese")' if condition == english_condition else condition, block)
            for condition, block in entries
        ]

    # The original scripts select gameplay branches and the save timestamp by language.
    def _zh_fix_save_screen(node):
        if isinstance(node, renpy.sl2.slast.SLIf):
            node.entries = _zh_add_language_to_english_branch(node.entries)
            for condition, block in node.entries:
                _zh_fix_save_screen(block)
        for child in getattr(node, "children", []):
            _zh_fix_save_screen(child)

    for _zh_statement in renpy.game.script.all_stmts:
        _zh_filename = _zh_statement.filename.replace(chr(92), "/").removeprefix("game/")
        if _zh_filename.endswith((".rpy", ".rpyc")) and "/" not in _zh_filename:
            if isinstance(_zh_statement, renpy.ast.If):
                _zh_statement.entries = _zh_add_language_to_english_branch(_zh_statement.entries)
            elif isinstance(_zh_statement, renpy.ast.Screen) and _zh_statement.screen.name == "file_picker":
                _zh_fix_save_screen(_zh_statement.screen)

    _zh_original_item_init = item.__init__

    def _zh_item_init(self, name, description):
        if not description and _preferences.language == _zh_language:
            description = "这是什么？"
        _zh_original_item_init(self, name, description)

    item.__init__ = _zh_item_init

    _zh_original_prefixes = renpy.loader.get_prefixes

    def _zh_asset_prefixes(tl=True, directory=None):
        prefixes = _zh_original_prefixes(tl, directory)
        if tl and _preferences.language == _zh_language:
            localized_prefix = config.tl_directory + "/schinese/"
            english_prefix = config.tl_directory + "/english/"
            result = []
            for prefix in prefixes:
                result.append(prefix)
                if prefix.startswith(localized_prefix):
                    result.append(english_prefix + prefix[len(localized_prefix):])
            return result
        return prefixes

    renpy.loader.get_prefixes = _zh_asset_prefixes

    _zh_flag = renpy.display.image.images.get(("langbutton",))
    if _zh_flag is not None:
        renpy.image("langbutton", ConditionSwitch(
            '_preferences.language == "schinese"', Null(960, 540),
            'True', _zh_flag, predict_all=False))

    def _zh_refresh_fonts():
        replacements = config.font_replacement_map
        for original in ("uabsans.ttf", "waldlolimon.ttf"):
            for bold in (False, True):
                for italic in (False, True):
                    key = (original, bold, italic)
                    if _preferences.language == _zh_language:
                        replacements[key] = (_zh_font, bold, italic)
                    else:
                        replacements.pop(key, None)

    config.change_language_callbacks.append(_zh_refresh_fonts)
    config.always_shown_screens.append("_zh_language_menu")
    if not persistent.zh_preview_installed:
        _preferences.language = _zh_language
        persistent.zh_preview_installed = True

translate schinese style default:
    font "tl/schinese/NotoSansCJKsc-Regular.otf"
    language "unicode"

screen _zh_language_menu():
    zorder 100
    if renpy.get_screen("main_menu"):
        if _preferences.language == "schinese":
            textbutton "简体中文预览":
                xalign 0.97
                ypos 173
                action ToggleScreen("_zh_language_picker")
                text_font _zh_font
                text_size 17
                background Solid("#2d2429de")
                text_color "#ffffff"
        else:
            textbutton "简体中文":
                xalign 0.97
                ypos 262
                text_font _zh_font
                text_size 17
                background Solid("#2d2429de")
                text_color "#ffffff"
                action Language("schinese")

screen _zh_language_picker():
    zorder 101
    modal True
    add Solid("#0008")
    frame:
        align (0.5, 0.5)
        background Solid("#30272e")
        padding (32, 22)
        vbox:
            spacing 8
            text "语言 / Language" font _zh_font size 23 color "#ffffff"
            for lang_name, caption in [("schinese", "简体中文预览"), ("english", "English"), (None, "Deutsch"), ("russian", "Русский")]:
                textbutton caption:
                    action [Hide("_zh_language_picker"), Language(lang_name)]
                    text_font (_zh_font if lang_name == "schinese" else "uabsans.ttf")
                    text_color "#ffffff"
                    text_hover_color "#e8a9bf"
                    text_size 20
    key "game_menu" action Hide("_zh_language_picker")
