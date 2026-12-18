from metric_collector.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_610010():
    raw = [" alpha ", "cache\n", "  ", "bravo"]
    assert process_data(raw) == ["alpha", "cache", "bravo"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ";"
    assert run_diagnostic(verbose=False) == 0
