class PebbleError(Exception):
    pass


class PebbleLexerError(PebbleError):
    pass


class PebbleSyntaxError(PebbleError):
    pass


class PebbleSemanticError(PebbleError):
    pass


class PebbleRuntimeError(PebbleError):
    pass
