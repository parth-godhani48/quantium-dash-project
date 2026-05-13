from app import app


# Test Header
def test_header_present(dash_duo):

    dash_duo.start_server(app)

    header = dash_duo.find_element("h1")

    assert header.text == "Soul Foods Sales Dashboard"


# Test Graph Exists
def test_graph_present(dash_duo):

    dash_duo.start_server(app)

    graph = dash_duo.find_element("#sales-chart")

    assert graph is not None


# Test Region Picker Exists
def test_region_picker_present(dash_duo):

    dash_duo.start_server(app)

    radio_buttons = dash_duo.find_element("#region-filter")

    assert radio_buttons is not None