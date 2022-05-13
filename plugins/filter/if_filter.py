# -*- coding: utf-8 -*-
# Copyright 2020 Red Hat
# GNU General Public License v3.0+
# (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)


"""
The index_of filter plugin
"""
from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = """
    name: if
    author: Bradley Thornton (@cidrblock)
    version_added: "2.1.0"
    short_description: Return one of two values based on the result of a test
    description:
    - Return one of two values based on the result of a test
    options:
      passed:
        description:
        - The value to return if the condition is met
        required: true
        type: raw
      left:
        description:
        - The left half of the conditional statement created.
        - Will be used as `left test (right)`
        type: raw
        required: True
      test:
        description:
        - The test to be used
        - Jinja2 includes the following tests U(http://jinja.palletsprojects.com/templates/#builtin-tests).
        - An overview of tests included in ansible U(https://docs.ansible.com/ansible/latest/user_guide/playbooks_tests.html)
        type: str
        required: True
      failed:
        description:
        - The value to return if the conditional statement fails
        type: raw
        required: true
      right:
        description:
        - The right half of the conditional statement created.
        - Will be used as `left test right`
        - Not required for simple tests (e.g.: C(true), C(false), C(even), C(odd))
        type: raw

    notes:
"""

EXAMPLES = r"""

"""

from ansible.errors import AnsibleFilterError
from ansible_collections.ansible.utils.plugins.module_utils.common.argspec_validate import (
    AnsibleArgSpecValidator,
)
from ansible_collections.ansible.utils.plugins.module_utils.common.index_of import (
    run_test,
)

try:
    from jinja2.filters import pass_environment
except ImportError:
    from jinja2.filters import environmentfilter as pass_environment


@pass_environment
def _if_filter(*args, **kwargs):
    """Return one of 2 values based on a condition."""

    keys = [
        "environment",
        "passed",
        "left",
        "test",
        "failed",
        "right",
    ]
    data = dict(zip(keys, args))
    data.update(kwargs)
    environment = data.pop("environment")
    aav = AnsibleArgSpecValidator(
        data=data, schema=DOCUMENTATION, name="ansible.utils.if"
    )
    valid, errors, updated_data = aav.validate()
    if not valid:
        raise AnsibleFilterError(errors)

    test_outcome = run_test(
        entry=updated_data["left"],
        test=updated_data["test"],
        right=updated_data["right"],
        tests=environment.tests,
    )
    if test_outcome:
        return updated_data["passed"]
    return updated_data["failed"]


class FilterModule(object):
    """A container for filter modules."""

    def filters(self):
        """A mapping of filter names to functions."""
        return {"if": _if_filter}
