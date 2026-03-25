from car import Car


def main():
    car_1 = Car("Toyota", "Corolla", 2022)
    car_1.get_info()

    car_2 = Car.from_vin("1HGBH41JXMN109186")
    car_2.get_info()

    Car.is_valid_year(2020)
    Car.is_valid_year(1800)
    Car.is_valid_year(2030)


if __name__ == "__main__":
    main()