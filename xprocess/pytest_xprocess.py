import os

import pytest
from _pytest._io import TerminalWriter

from xprocess import XProcess


def get_log_files(root_dir):
    pass


def getrootdir(config):
    pass


def pytest_addoption(parser):
    pass


def pytest_cmdline_main(config):
    pass


@pytest.fixture(scope="session")
def xprocess(request):
    """yield session-scoped XProcess helper to manage long-running
    processes required for testing."""
    pass


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    pass


def pytest_unconfigure(config):
    pass


def pytest_configure(config):
    pass


class InterruptionHandler:
    """The purpose of this class is exposing the
    config object containing references necessary
    to properly clean-up in the event of an exception
    during test runs"""

    def pytest_configure(self, config):
        pass

    def info_objects(self):
        pass

    def interruption_clean_up(self):
        pass

    def pytest_keyboard_interrupt(self, excinfo):
        pass

    def pytest_internalerror(self, excrepr, excinfo):
        pass
