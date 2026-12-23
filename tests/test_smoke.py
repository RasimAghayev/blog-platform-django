"""Smoke tests: the project boots, passes system checks, routes URLs."""
import os
import subprocess
import sys
from pathlib import Path

from django.conf import settings
from django.core.management import call_command
from django.urls import get_resolver

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def test_system_checks_pass():
    call_command("check", fail_level="WARNING")


def test_root_urlconf_points_to_project_urls():
    assert settings.ROOT_URLCONF == "blog.urls"
    assert get_resolver().urlconf_name == "blog.urls"


def test_manage_py_runs_without_settings_env():
    env = {k: v for k, v in os.environ.items() if k != "DJANGO_SETTINGS_MODULE"}
    result = subprocess.run(
        [sys.executable, "manage.py", "check"],
        cwd=PROJECT_ROOT,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
