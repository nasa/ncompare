import csv

import netCDF4
import openpyxl
import pytest

from ncompare.core import compare
from ncompare.printing import Outputter, _escape_csv_cell

FORMULA_TEXT = "=1+1"


def _write_netcdf_with_attributes(path, attributes):
    with netCDF4.Dataset(path, "w") as dataset:
        dataset.createDimension("x", 2)
        variable = dataset.createVariable("temperature", "f4", ("x",))
        for name, value in attributes.items():
            variable.setncattr(name, value)


@pytest.fixture
def formula_files(temp_data_dir):
    """Two netCDF files whose variable attributes begin with spreadsheet formula characters."""
    attributes = {
        "equals_attr": FORMULA_TEXT,
        "plus_attr": "+SUM(A1:A2)",
        "minus_attr": "-2+3+cmd",
        "at_attr": "@SUM(A1)",
        "tab_attr": "\t=1+1",
        "fill_attr": "-9999.0",
    }
    path_a = temp_data_dir / "formula_a.nc"
    path_b = temp_data_dir / "formula_b.nc"
    _write_netcdf_with_attributes(path_a, attributes)
    _write_netcdf_with_attributes(path_b, attributes)
    return path_a, path_b


def _cells_with_label(rows, label):
    matches = [row for row in rows if row and row[0] == label]
    assert matches, f"{label!r} was not written to the report"
    return matches[0]


def test_xlsx_attribute_beginning_with_equals_is_stored_as_text(formula_files, temp_data_dir):
    path_a, path_b = formula_files
    out_path = temp_data_dir / "formula_output.xlsx"

    compare(path_a, path_b, show_attributes=True, file_xlsx=str(out_path))

    sheet = openpyxl.load_workbook(out_path).active
    rows = [[cell for cell in row] for row in sheet.iter_rows()]
    row = next(r for r in rows if r[0].value == "equals_attr:")
    for cell in row[1:3]:
        assert cell.value == FORMULA_TEXT
        assert cell.data_type == "s"


def test_csv_attributes_beginning_with_formula_characters_are_escaped(formula_files, temp_data_dir):
    path_a, path_b = formula_files
    out_path = temp_data_dir / "formula_output.csv"

    compare(path_a, path_b, show_attributes=True, file_csv=str(out_path))

    with open(out_path, newline="", encoding="utf-8") as target:
        rows = list(csv.reader(target))

    for label, value in [
        ("equals_attr:", FORMULA_TEXT),
        ("plus_attr:", "+SUM(A1:A2)"),
        ("minus_attr:", "-2+3+cmd"),
        ("at_attr:", "@SUM(A1)"),
        ("tab_attr:", "\t=1+1"),
    ]:
        row = _cells_with_label(rows, label)
        assert row[1] == "'" + value
        assert row[2] == "'" + value

    # A negative fill value is an ordinary number and is left unchanged.
    row = _cells_with_label(rows, "fill_attr:")
    assert row[1] == "-9999.0"
    assert row[2] == "-9999.0"


def test_csv_report_layout_cells_are_unchanged(formula_files, temp_data_dir):
    path_a, path_b = formula_files
    out_path = temp_data_dir / "formula_output.csv"

    compare(path_a, path_b, show_attributes=True, file_csv=str(out_path))

    with open(out_path, newline="", encoding="utf-8") as target:
        rows = list(csv.reader(target))

    assert any(row[:3] == ["-", "-", "-"] for row in rows)
    assert any(row and row[0] == "-----VARIABLE-----:" for row in rows)
    assert any(cell.startswith("\t") for row in rows for cell in row)
    assert not any(
        cell.startswith("'") and cell[1:].lstrip("\t\r ") == "" for row in rows for cell in row
    )
    # Separator rows and the variable label are never prefixed.
    for row in rows:
        for cell in row:
            if set(cell) == {"-"} or cell == "-----VARIABLE-----:":
                assert not cell.startswith("'")


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("=1+1", "'=1+1"),
        ("+SUM(A1)", "'+SUM(A1)"),
        ("-2+3", "'-2+3"),
        ("@SUM(A1)", "'@SUM(A1)"),
        ("\t=1+1", "'\t=1+1"),
        ("\r=1+1", "'\r=1+1"),
        ("  =1+1", "'  =1+1"),
        ("-----2+3", "'-----2+3"),
        ("-9999.0", "-9999.0"),
        ("-3", "-3"),
        ("+1.5e-3", "+1.5e-3"),
        ("-", "-"),
        ("---", "---"),
        ("-----VARIABLE-----:", "-----VARIABLE-----:"),
        ("\tAre all items the same? ---> True.", "\tAre all items the same? ---> True."),
        ("temperature", "temperature"),
        ("", ""),
    ],
)
def test_escape_csv_cell(value, expected):
    assert _escape_csv_cell(value) == expected


def test_writers_do_not_change_stored_history(tmp_path):
    out = Outputter(keep_print_history=True)
    out._line_history = [["equals_attr:", "=1+1", "=1+1", "***"]]

    out.write_history_to_excel(tmp_path / "history.xlsx")
    out.write_history_to_csv(tmp_path / "history.csv")

    assert out._line_history[0][:3] == ["equals_attr:", "=1+1", "=1+1"]
