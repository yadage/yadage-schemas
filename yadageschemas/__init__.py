import json

from importlib.resources import files

# FIXME: Import order must be before yadageschemas.utils to avoid circular import
schemadir = files("yadageschemas")

from . import dialects
from .utils import WithJsonRefEncoder
from .validator import validate_spec


def load(spec, specopts, validate = True, validopts = None, dialect = 'raw_with_defaults'):
    data = dialects.handlers[dialect](spec, specopts)
    if validate:
        validate_spec(data,validopts)
    return json.loads(json.dumps(data, cls=WithJsonRefEncoder))
