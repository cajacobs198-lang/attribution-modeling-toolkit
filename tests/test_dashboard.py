from streamlit.testing.v1 import AppTest


def test_bundled_dashboard_renders():
    page = AppTest.from_file("src/attribution/dashboard.py").run(timeout=30)
    assert not page.exception
    credit = page.dataframe[0].value
    assert credit.loc["paid_social", "first_touch"] == 8
    assert credit.loc["paid_social", "last_touch"] == 0
    assert credit.loc["direct", "last_touch"] == 11
