"""thumbnail framing for scenes141: the hook frame (no captions) shifted down so the kid + cookie tin sit under the title"""
import scenes141 as _S
_noop = lambda *a, **k: None
_S.HOOKCAM = (1300, 830, 0.95)
_S.card = _S.label = _S.label2 = _noop
render1 = _S.render1
