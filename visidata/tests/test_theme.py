import visidata


def test_builtin_theme_names():
    assert list(visidata.vd.themes.keys()) == [
        'gruvbox-dark-medium',
        'gruvbox-light-medium',
    ]


def test_default_theme_option_is_gruvbox_dark_medium():
    assert visidata.vd.options.theme == 'gruvbox-dark-medium'


def test_startup_and_reset_theme_use_gruvbox_dark_medium():
    vd = visidata.vd
    startup_theme = visidata.theme.run

    vd.set_theme('gruvbox-light-medium')
    assert vd.options.color_default == vd.themes['gruvbox-light-medium']['color_default']

    startup_theme(vd)
    assert vd.options.color_default == vd.themes['gruvbox-dark-medium']['color_default']
    assert vd.options.color_menu == vd.themes['gruvbox-dark-medium']['color_menu']

    vd.set_theme('gruvbox-light-medium')
    visidata.BaseSheet('theme_test').execCommand('theme-default', vdglobals=vd.getGlobals())
    assert vd.options.color_default == vd.themes['gruvbox-dark-medium']['color_default']
    assert vd.options.color_status == vd.themes['gruvbox-dark-medium']['color_status']
