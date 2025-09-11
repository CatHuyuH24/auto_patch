# test_calculator.py

from calculator import add, subtract

def test_add():
  """
  Tests the add function. This test will fail initially.
  """
  assert add(2, 3) == 5

def test_subtract():
  """
  Tests the subtract function. This test should pass.
  """
  assert subtract(10, 4) == 6