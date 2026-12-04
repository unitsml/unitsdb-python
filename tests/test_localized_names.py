from unitsdb import Lookup, find, names_for, primary_name


def test_primary_name_falls_back_to_the_first_name():
    meter = find(Lookup.UNIT_ID, "NISTu1")
    assert primary_name(meter, "en")["value"] == "metre"
    assert len(names_for(meter, "fr")) == 1


def test_primary_name_prefers_an_explicit_primary():
    record = {
        "names": [
            {"value": "metre", "lang": "en"},
            {"value": "meter", "lang": "en", "primary": True},
        ]
    }
    assert primary_name(record, "en")["value"] == "meter"
