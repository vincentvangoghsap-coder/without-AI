'''
クラス year_date のコンストラクタは西暦年を引数とし、 そのオブジェクトは、その年の日付を西暦年と月と日のタプルとして生成するイテレータとします。 クラス year_date を定義する。西暦年が閏年かどうかは、 400で割り切れるか、100で割り切れずに4で割り切れるかで判定してください。
Define a class year_date whose constructor takes a year as a parameter, and whose instance is an iterator that produces dates in that year as tuples of the year, a month and a day. It is assumed that a year is a leap year if it is divisible by 400, or it is not divisible by 100 but divisible by 4.
'''
class year_date:
  def __init__(self, year):
    self.year = year
    self.month = 1
    self.day = 1
    self.days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if year % 400 == 0 or (year % 100 != 0 and year % 4 == 0):
      self.days[1] = 29

  def __iter__(self):
    return self

  def __next__(self):
    if  self.month > 12:
      raise StopIteration
    result = (self.year, self.month, self.day)
    self.day += 1
    if self.day > self.days[self.month - 1]:
      self.day = 1
      self.month += 1
    return result


yd = year_date(2020)
assert next(yd) == (2020, 1, 1)
for _ in range(100):
    next(yd)
assert next(yd) == (2020, 4, 11)

yd = year_date(2021)
for _ in range(100):
    next(yd)
assert next(yd) == (2021, 4, 11)

yd = year_date(2024)
for _ in range(365):
    next(yd)
assert next(yd) == (2024, 12, 31)
try:
    next(yd)
    assert False
except StopIteration:
    pass
