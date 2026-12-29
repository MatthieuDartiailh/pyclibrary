"""Regression for MatthieuDartiailh/pyclibrary#38."""
from pyclibrary.c_library import CFunction
from pyclibrary.c_parser import Type


class _DummyLib:
    def _get_type(self, typ):
        return typ

    def _init_function(self, wrapper):
        return None


def test_stdcall_return_type_does_not_call_remove_on_type():
    sig = [Type("int", "__stdcall"), ()]
    wrapper = CFunction(_DummyLib(), func=None, sig=sig, name="myfunc", lock_call=False)
    assert "__stdcall" not in wrapper.sig[0]
    assert wrapper.sig[0].type_spec == "int"


def test_stdcall_still_strips_legacy_list_signatures():
    sig = [["int", "__stdcall"], []]
    wrapper = CFunction(_DummyLib(), func=None, sig=sig, name="myfunc", lock_call=False)
    assert "__stdcall" not in wrapper.sig[0]
