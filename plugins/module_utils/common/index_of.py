# -*- coding: utf-8 -*-
# Copyright 2020 Red Hat
# GNU General Public License v3.0+
# (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)


"""
The index_of plugin common code
"""
from __future__ import absolute_import, division, print_function

__metaclass__ = type


from ansible.module_utils.six import string_types, integer_types
from ansible_collections.ansible.utils.plugins.plugin_utils.common import (
    list_to_and_str,
    raise_error,
    run_test,
    to_well_known_type,
)


def index_of(
    data,
    test,
    value=None,
    key=None,
    wantlist=False,
    fail_on_missing=False,
    tests=None,
):
    """Find the index or indices of entries in list of objects"

    :param data: The data passed in (data|index_of(...))
    :type data: unknown
    :param test: the test to use
    :type test: jinja2 test
    :param value: The value to use for the test
    :type value: unknown
    :param key: The key to use when a list of dicts is passed
    :type key: valid key type
    :param want_list: always return a list, even if 1 index
    :type want_list: bool
    :param fail_on_missing: Should we fail if key not found?
    :type fail_on_missing: bool
    :param tests: The jinja tests from the current environment
    :type tests: ansible.template.JinjaPluginIntercept
    """
    res = list()
    if key is None:
        for idx, entry in enumerate(data):
            result = run_test(entry, test, value, tests)
            if result:
                res.append(idx)

    elif isinstance(key, (string_types, integer_types, bool)):

        if not all(isinstance(entry, dict) for entry in data):
            all_tipes = [
                type(to_well_known_type(entry)).__name__ for entry in data
            ]
            msg = (
                "When a key name is provided, all list entries are required to "
                "be dictionaries, got {str_tipes}"
            ).format(str_tipes=list_to_and_str(all_tipes))
            raise_error(msg)
        errors = []
        for idx, dyct in enumerate(data):
            if key in dyct:
                entry = dyct.get(key)
                result = run_test(entry, test, value, tests)
                if result:
                    res.append(idx)
            elif fail_on_missing:
                msg = (
                    "'{key}' was not found in '{dyct}' at [{index}]"
                ).format(key=key, dyct=dyct, index=idx)
                errors.append(msg)
        if errors:
            raise_error(
                ("{errors}. fail_on_missing={fom}").format(
                    errors=list_to_and_str(errors), fom=str(fail_on_missing)
                )
            )
    else:
        msg = "Unknown key type, key ({key}) was a {type}. ".format(
            key=key, type=type(to_well_known_type(key)).__name__
        )
        raise_error(msg)
    if len(res) == 1 and not wantlist:
        return res[0]
    return res
