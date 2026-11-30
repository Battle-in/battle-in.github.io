"""
Автопроверка практики «GoRent» (oop_gorent.html).

Положите рядом свой файл gorent.py и запустите:
    python3 test_gorent.py        # все этапы
    python3 test_gorent.py 1 2    # только этапы 1 и 2

Файл не редактируйте: тесты проверяют интерфейс из условия.
"""

import inspect
import sys
import traceback

TESTS = {}


def stage(number):
    def decorator(func):
        TESTS.setdefault(number, []).append(func)
        return func
    return decorator


def raises(exc_type, func, *args, **kwargs):
    try:
        func(*args, **kwargs)
    except exc_type:
        return True
    except Exception as e:
        raise AssertionError(f"ожидалось {exc_type.__name__}, получено {type(e).__name__}: {e}")
    raise AssertionError(f"ожидалось исключение {exc_type.__name__}, но его не было")


def g():
    import gorent
    return gorent


# ---------- Этап 1. Инкапсуляция ----------

@stage(1)
def test_exceptions_hierarchy():
    m = g()
    for name in ("VehicleNotFoundError", "VehicleUnavailableError", "AccessDeniedError"):
        assert issubclass(getattr(m, name), m.RentalError), f"{name} должен наследоваться от RentalError"
    assert issubclass(m.RentalError, Exception)


@stage(1)
def test_client_basic():
    m = g()
    c = m.Client("Аня", 25, has_license=True, balance=1000)
    assert c.name == "Аня" and c.age == 25 and c.has_license is True
    assert c.balance == 1000
    c.deposit(500)
    assert c.balance == 1500
    c.charge(2000)
    assert c.balance == -500, "баланс может уйти в минус"
    assert c.has_debt() is True


@stage(1)
def test_client_validation():
    m = g()
    raises(ValueError, m.Client, "Малыш", 10)
    raises(ValueError, m.Client, "Должник", 20, balance=-1)
    c = m.Client("Боря", 18)
    raises(ValueError, c.deposit, 0)
    raises(ValueError, c.deposit, -100)
    raises(ValueError, c.charge, -1)


@stage(1)
def test_client_readonly():
    m = g()
    c = m.Client("Аня", 25, balance=100)
    for attr in ("name", "age", "has_license", "balance"):
        raises(AttributeError, setattr, c, attr, 0)


@stage(1)
def test_vehicle_is_abstract():
    m = g()
    raises(TypeError, m.Vehicle, "V-1", "Абстракция", 5)


@stage(1)
def test_vehicle_encapsulation():
    m = g()
    b = m.Bike("B-1", "Stels", 3)
    assert b.vehicle_id == "B-1" and b.model == "Stels"
    assert b.is_available is True
    assert b.mileage_km == 0
    for attr in ("vehicle_id", "model", "is_available", "mileage_km"):
        raises(AttributeError, setattr, b, attr, 1)
    b.price_per_minute = 4
    assert b.price_per_minute == 4
    raises(ValueError, setattr, b, "price_per_minute", 0)
    raises(ValueError, m.Bike, "B-2", "Stels", -1)


@stage(1)
def test_vehicle_rent_cycle():
    m = g()
    b = m.Bike("B-1", "Stels", 3)
    raises(m.RentalError, b.finish_rent, 1)
    b.start_rent()
    assert b.is_available is False
    raises(m.VehicleUnavailableError, b.start_rent)
    raises(ValueError, b.finish_rent, -1)
    b.finish_rent(2.5)
    assert b.is_available is True
    assert b.mileage_km == 2.5


# ---------- Этап 2. Наследование ----------

@stage(2)
def test_subclasses():
    m = g()
    for cls, kind in ((m.Bike, "bike"), (m.ElectricScooter, "scooter"), (m.Car, "car")):
        assert issubclass(cls, m.Vehicle), f"{cls.__name__} должен наследоваться от Vehicle"
        assert cls.kind == kind, f"{cls.__name__}.kind должен быть {kind!r}"


@stage(2)
def test_scooter_battery():
    m = g()
    s = m.ElectricScooter("S-1", "Ninebot", 7)
    assert s.battery == 100
    raises(ValueError, m.ElectricScooter, "S-2", "Ninebot", 7, battery=101)
    raises(ValueError, m.ElectricScooter, "S-3", "Ninebot", 7, battery=-5)
    raises(AttributeError, setattr, s, "battery", 50)
    s.start_rent()
    s.finish_rent(4)
    assert s.battery == 80, "5% заряда за каждый км"
    assert s.mileage_km == 4, "пробег должен учитываться и у самоката (super)"
    s.start_rent()
    s.finish_rent(100)
    assert s.battery == 0, "заряд не уходит ниже 0"
    s.charge()
    assert s.battery == 100


@stage(2)
def test_str_contains_info():
    m = g()
    s = m.ElectricScooter("S-1", "Ninebot", 7, battery=42)
    text = str(s)
    assert "S-1" in text and "Ninebot" in text and "42" in text, f"__str__ самоката: {text!r}"
    c = m.Car("C-1", "Kia Rio", 12)
    assert "C-1" in str(c) and "Kia Rio" in str(c)


# ---------- Этап 3. Полиморфизм ----------

@stage(3)
def test_costs():
    m = g()
    assert m.Bike("B", "x", 3).calculate_cost(30, 5) == 90
    assert m.Bike("B", "x", 3).calculate_cost(1000, 5) == 500, "у велосипеда потолок 500 ₽"
    assert m.ElectricScooter("S", "x", 7).calculate_cost(10, 3) == 120
    assert m.Car("C", "x", 12).calculate_cost(60, 25) == 60 * 12 + 25 * 10 + 200


@stage(3)
def test_access_rules():
    m = g()
    adult = m.Client("Аня", 25, has_license=True, balance=1000)
    young = m.Client("Петя", 19, has_license=True, balance=1000)
    nolic = m.Client("Оля", 30, has_license=False, balance=1000)
    debtor = m.Client("Вася", 30, has_license=True, balance=0)
    debtor.charge(1)

    car = m.Car("C-1", "Kia", 12)
    assert car.can_be_rented_by(adult) is True
    assert car.can_be_rented_by(young) is False, "машина — только с 21 года"
    assert car.can_be_rented_by(nolic) is False, "машина — только с правами"
    assert car.can_be_rented_by(debtor) is False, "должникам нельзя"

    low = m.ElectricScooter("S-1", "x", 7, battery=14)
    ok = m.ElectricScooter("S-2", "x", 7, battery=15)
    assert low.can_be_rented_by(nolic) is False, "самокат с зарядом < 15% не выдаётся"
    assert ok.can_be_rented_by(nolic) is True

    bike = m.Bike("B-1", "x", 3)
    assert bike.can_be_rented_by(young) is True
    bike.start_rent()
    assert bike.can_be_rented_by(young) is False, "занятый транспорт недоступен"


# ---------- Этап 4. Сервис проката ----------

def make_service():
    m = g()
    srv = m.RentalService()
    srv.add_vehicle(m.Bike("B-1", "Stels", 3))
    srv.add_vehicle(m.ElectricScooter("S-1", "Ninebot", 7))
    srv.add_vehicle(m.ElectricScooter("S-2", "Ninebot", 7, battery=10))
    srv.add_vehicle(m.Car("C-1", "Kia Rio", 12))
    return m, srv


@stage(4)
def test_service_catalog():
    m, srv = make_service()
    raises(ValueError, srv.add_vehicle, m.Bike("B-1", "Дубль", 3))
    assert srv.get_vehicle("C-1").model == "Kia Rio"
    raises(m.VehicleNotFoundError, srv.get_vehicle, "X-404")
    ids = {v.vehicle_id for v in srv.available_vehicles()}
    assert ids == {"B-1", "S-1", "S-2", "C-1"}
    student = m.Client("Петя", 19, balance=300)
    ids = {v.vehicle_id for v in srv.available_vehicles(student)}
    assert ids == {"B-1", "S-1"}, f"для Пети доступны только B-1 и S-1, получено {ids}"


@stage(4)
def test_service_rental_flow():
    m, srv = make_service()
    anna = m.Client("Аня", 25, has_license=True, balance=1000)
    rental = srv.start_rental(anna, "C-1")
    assert rental.client is anna and rental.vehicle.vehicle_id == "C-1"
    assert rental.is_finished is False and rental.cost is None
    assert srv.get_vehicle("C-1").is_available is False

    cost = srv.finish_rental(rental, 30, 10)
    assert cost == 30 * 12 + 10 * 10 + 200
    assert rental.is_finished is True and rental.cost == cost
    assert anna.balance == 1000 - cost
    assert srv.get_vehicle("C-1").is_available is True
    assert srv.get_vehicle("C-1").mileage_km == 10
    raises(m.RentalError, srv.finish_rental, rental, 10, 1)


@stage(4)
def test_service_errors():
    m, srv = make_service()
    anna = m.Client("Аня", 25, has_license=True, balance=1000)
    petya = m.Client("Петя", 19, has_license=True, balance=1000)
    raises(m.VehicleNotFoundError, srv.start_rental, anna, "X-404")
    raises(m.AccessDeniedError, srv.start_rental, petya, "C-1")
    raises(m.AccessDeniedError, srv.start_rental, anna, "S-2")
    r = srv.start_rental(anna, "B-1")
    raises(m.VehicleUnavailableError, srv.start_rental, petya, "B-1")
    raises(ValueError, srv.finish_rental, r, 0, 1)


@stage(4)
def test_service_debt_and_reports():
    m, srv = make_service()
    petya = m.Client("Петя", 19, balance=100)
    r1 = srv.start_rental(petya, "S-1")
    srv.finish_rental(r1, 20, 4)
    assert petya.balance == 100 - 190
    raises(m.AccessDeniedError, srv.start_rental, petya, "B-1")
    petya.deposit(500)
    r2 = srv.start_rental(petya, "B-1")
    srv.finish_rental(r2, 10, 2)
    anna = m.Client("Аня", 25, has_license=True, balance=5000)
    r3 = srv.start_rental(anna, "C-1")
    srv.finish_rental(r3, 60, 30)
    srv.start_rental(anna, "S-1")

    assert srv.total_revenue() == 190 + 30 + 1220
    assert srv.revenue_by_kind() == {"scooter": 190, "bike": 30, "car": 1220}


@stage(4)
def test_service_is_polymorphic():
    m = g()
    source = inspect.getsource(m.RentalService)
    for banned in ("isinstance", "type(", ".kind ==", "Bike", "ElectricScooter", "Car"):
        assert banned not in source, (
            f"в RentalService найдено {banned!r}: сервис не должен знать о конкретных типах транспорта"
        )

    class Segway(m.Vehicle):
        kind = "segway"

        def calculate_cost(self, minutes, distance_km):
            return 100

    srv = m.RentalService()
    srv.add_vehicle(Segway("G-1", "Ninebot S", 1))
    c = m.Client("Аня", 25, balance=500)
    srv.finish_rental(srv.start_rental(c, "G-1"), 5, 1)
    assert srv.revenue_by_kind() == {"segway": 100}, "новый тип должен работать без правок сервиса"


def main():
    stages = [int(a) for a in sys.argv[1:]] or sorted(TESTS)
    passed = failed = 0
    for number in stages:
        print(f"\n=== Этап {number} ===")
        for test in TESTS.get(number, []):
            try:
                test()
            except Exception as e:
                failed += 1
                print(f"  FAIL {test.__name__}: {type(e).__name__}: {e}")
                if not isinstance(e, AssertionError):
                    tb = traceback.extract_tb(e.__traceback__)[-1]
                    print(f"       ({tb.filename}:{tb.lineno})")
            else:
                passed += 1
                print(f"  ok   {test.__name__}")
    print(f"\nИтого: {passed} пройдено, {failed} не пройдено")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
