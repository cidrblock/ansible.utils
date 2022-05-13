# -*- coding: utf-8 -*-
# Copyright 2020 Red Hat
# GNU General Public License v3.0+
# (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)


"""
Tests for the the if plugin
"""
from __future__ import absolute_import, division, print_function

__metaclass__ = type

import pytest
from ansible_collections.ansible.utils.plugins.filter.if_filter import (
    _if_filter,
)
from jinja2 import Environment


class Scenario:
    """A scenario to test with"""

    def __init__(self, comment, expected, failed, left, passed, right, test):
        self.comment = comment
        self.expected = expected
        self.failed = failed
        self.left = left
        self.passed = passed
        self.right = right
        self.test = test

    def __str__(self):
        return self.comment


scenarios = (
    Scenario(
        comment="Simple bool pass",
        expected=True,
        failed=False,
        left=True,
        passed=True,
        right=True,
        test="eq",
    ),
    Scenario(
        comment="Simple bool fail",
        expected=False,
        failed=False,
        left=True,
        passed=True,
        right=True,
        test="!=",
    ),
    Scenario(
        comment="Simple int fail",
        expected=1,
        failed=0,
        left=5,
        passed=1,
        right=5,
        test="eq",
    ),
    Scenario(
        comment="Simple int fail",
        expected=0,
        failed=0,
        left=5,
        passed=1,
        right=10,
        test="gt",
    ),
)


@pytest.mark.parametrize("scenario", scenarios, ids=str)
def test_usage(scenario):
    """Test simple if statements"""
    result = _if_filter(
        environment=Environment(),
        failed=scenario.failed,
        left=scenario.left,
        passed=scenario.passed,
        right=scenario.right,
        test=scenario.test,
    )
    assert result == scenario.expected
