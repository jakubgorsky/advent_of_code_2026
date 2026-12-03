from colorama import Fore, Back, Style
from typing import Optional
import __main__
import colorama
import functools
import inspect
import os
import sys
import traceback

__VERSION__ = "v0.2a1"

class Vane:
    instance = None

    @classmethod
    def init(cls, LOGFILE_PATH, QUIET=False, LOG_LEVEL="INFO"):
        if cls.instance is not None:
            cls.instance.close()
            cls.instance._reconfigure(LOGFILE_PATH, QUIET, LOG_LEVEL)
        else:
            cls.instance = cls._create_instance(LOGFILE_PATH, QUIET=QUIET, LOG_LEVEL=LOG_LEVEL)

    @classmethod
    def _create_instance(cls, LOGFILE_PATH, QUIET=False, LOG_LEVEL="INFO"):
        return cls(LOGFILE_PATH, QUIET=QUIET, LOG_LEVEL=LOG_LEVEL)

    def _reconfigure(self, LOGFILE_PATH, QUIET, LOG_LEVEL):
        self.logfile = LOGFILE_PATH
        self.quiet = QUIET
        if LOG_LEVEL not in self.levels:
            raise RuntimeError("Trying to set unknown log level. Check documentation.")
        self.log_level = LOG_LEVEL

        if self.logfile and (self.log_file_handle is None or self.log_file_handle.name != self.logfile):
            if self.log_file_handle:
                self.log_file_handle.close()
            try:
                self.log_file_handle = open(self.logfile, 'a', encoding='utf-8')
            except IOError as e:
                sys.stderr.write(f"ERROR: Could not open log file {self.logfile}: {e}\n")
                self.log_file_handle = None
        elif not self.logfile and self.log_file_handle:
            self.log_file_handle.close()
            self.log_file_handle = None

    def __init__(self, LOGFILE_PATH, QUIET=False, LOG_LEVEL="INFO"):
        if Vane.instance is not None and Vane.instance is not self:
            raise RuntimeError("Vane should be a singleton. Use Vane.init() to create or get the instance.")

        self.logfile = LOGFILE_PATH
        self.quiet = QUIET
        self.log_file_handle = None
        self.levels = ["TRACE", "DEBUG", "INFO", "PLAIN", "NOTE", "WARN", "ERROR", "CRITICAL", "ALERT", "EMERGENCY"]
        if LOG_LEVEL not in self.levels:
            raise RuntimeError("Trying to set unknown log level. Check documentation.")
        self.log_level = LOG_LEVEL
        if self.logfile:
            try:
                self.log_file_handle = open(self.logfile, 'a', encoding='utf-8')
            except IOError as e:
                sys.stderr.write(f"ERROR: Could not open log file {self.logfile}: {e}\n")
                self.log_file_handle = None

        # We use 2 here becase of how the stack and Vane works. If we used 1 or 2 we would get _log and loglevel 
        # instead of the actual caller of log function
        self.PARENT_FUNCTION_NUMBER = 2

    def _should_log(self, level_str):
        if self.quiet: return False
        try:
            return self.levels.index(level_str.upper()) >= self.levels.index(self.log_level.upper())
        except ValueError:
            sys.stderr.write(f"ERROR: Unknown log level: {level_str}\n")
            return False

    def _log_message(self, message, level_str, exc=None):
        """
        Log everything to logfile fwith full information (caller file, function, and line),
        Log to console only if above or equal to the current log level.
        Console logging contains all data only for debug, error and above error levels.
        """
        if exc:
            origin = traceback.extract_tb(exc.__traceback__)[-1]
        else:
            origin = traceback.extract_stack()[-3]
        caller_function = origin.name
        caller_file = origin.filename
        caller_line = origin.lineno

        # Strip unnecessary directory info from logfile - begin with path relative to source code root dir
        entrypoint_dir = os.path.dirname(os.path.abspath(__main__.__file__))
        relative_path = os.path.relpath(caller_file, entrypoint_dir)

        file_output = f"[{level_str}] in \"{relative_path}:{caller_function}:{caller_line}\": {message}"

        if self.log_file_handle:
            try:
                self.log_file_handle.write(f"{file_output}\n")
                self.log_file_handle.flush()
            except IOError as e:
                sys.stderr.write(f"ERROR: Could not write to log file {self.logfile}: {e}\n")

        if not self._should_log(level_str):
            return

        if self.levels.index(level_str.upper()) < self.levels.index("ERROR") and self.levels.index(level_str.upper()) > self.levels.index("DEBUG"):
            console_output_str = f"{self._get_level_colours(level_str)}[{level_str}] : {message}{Style.RESET_ALL}"
        else:
            console_output_str = f"{self._get_level_colours(level_str)}[{level_str}] in \"{relative_path}:{caller_function}:{caller_line}\": {message}{Style.RESET_ALL}"
        if level_str == "PLAIN":
            print(console_output_str[9:])
        else:
            print(console_output_str)

        return console_output_str

    def _get_level_colours(self, level_code):
        level_map = {
            "PLAIN": "",
            "EMERGENCY": f"{Style.BRIGHT}{Fore.WHITE}{Back.RED}",
            "ALERT": f"{Style.BRIGHT}{Fore.RED}",
            "CRITICAL": f"{Style.BRIGHT}{Fore.RED}",
            "ERROR": f"{Fore.RED}",
            "WARN": f"{Fore.YELLOW}",
            "NOTE": f"{Fore.BLUE}",
            "INFO": f"{Fore.GREEN}",
            "DEBUG": f"{Fore.CYAN}",
            "TRACE": f"{Fore.WHITE}"
        }
        return level_map.get(level_code)

    def close(self):
        if self.log_file_handle:
            self.log_file_handle.close()
            self.log_file_handle = None

    # --- Public API for log levels ---
    def trace(self, message, exc=None): return self._log_message(message, "TRACE", exc=exc)
    def debug(self, message, exc=None): return self._log_message(message, "DEBUG", exc=exc)
    def info(self, message, exc=None): return self._log_message(message, "INFO", exc=exc)
    def note(self, message, exc=None): return self._log_message(message, "NOTE", exc=exc)
    def warn(self, message, exc=None): return self._log_message(message, "WARN", exc=exc)
    def error(self, message, exc=None): return self._log_message(message, "ERROR", exc=exc)
    def alert(self, message, exc=None): return self._log_message(message, "ALERT", exc=exc)
    def critical(self, message, exc=None): return self._log_message(message, "CRITICAL", exc=exc)
    def emergency(self, message, exc=None): return self._log_message(message, "EMERGENCY", exc=exc)
    def log(self, message, exc=None): return self._log_message(message, "PLAIN", exc=exc)

    @classmethod
    def set_loglevel(cls, LOGLEVEL): return cls.instance.init(cls.instance.logfile, cls.instance.quiet, LOGLEVEL)
    @classmethod
    def set_quiet(cls, QUIET): return cls.instance.init(cls.instance.logfile, QUIET, cls.instance.log_level)
    @classmethod
    def set_logfile(cls, LOGFILE): return cls.instance.init(LOGFILE, cls.instance.quiet, cls.instance.log_level)
    @classmethod
    def get_loglevel(cls): return cls.instance.log_level
    @classmethod
    def get_quiet(cls): return cls.instance.quiet
    @classmethod
    def get_logfile(cls): return cls.instance.logfile


Vane.init(None)

trace = functools.partial(Vane.instance.trace)
debug = functools.partial(Vane.instance.debug)
info = functools.partial(Vane.instance.info)
note = functools.partial(Vane.instance.note)
warn = functools.partial(Vane.instance.warn)
error = functools.partial(Vane.instance.error)
critical = functools.partial(Vane.instance.critical)
alert = functools.partial(Vane.instance.alert)
emergency = functools.partial(Vane.instance.emergency)
log = functools.partial(Vane.instance.log)