# -*- coding: utf-8 -*-
#
# Copyright (C) 2024-2026 CESNET z.s.p.o.
#
# marshmallow-i18n-messages is free software; you can redistribute it and/or modify
# it under the terms of the MIT License; see LICENSE file for more details.

"""ValidationError must keep marshmallow's positional arguments after patching."""

from marshmallow import ValidationError


def test_validation_error_accepts_positional_field_name(applied_translations):
    error = ValidationError("id or free text, not both", "rights")

    assert error.messages == ["id or free text, not both"]
    assert error.field_name == "rights"


def test_validation_error_accepts_positional_data_and_valid_data(applied_translations):
    error = ValidationError("bad value", "age", {"age": -1}, {"age": 0})

    assert error.messages == ["bad value"]
    assert error.field_name == "age"
    assert error.data == {"age": -1}
    assert error.valid_data == {"age": 0}


def test_validation_error_accepts_keyword_field_name(applied_translations):
    error = ValidationError("bad value", field_name="rights")

    assert error.messages == ["bad value"]
    assert error.field_name == "rights"
