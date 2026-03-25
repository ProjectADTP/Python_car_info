class Car:
    YEAR_CODES = {
        'A': 2010, 'B': 2011, 'C': 2012, 'D': 2013, 'E': 2014,
        'F': 2015, 'G': 2016, 'H': 2017, 'J': 2018, 'K': 2019,
        'L': 2020, 'M': 2021, 'N': 2022, 'P': 2023, 'R': 2024,
        'S': 2025, 'T': 2026
    }

    MANUFACTURERS = {
        '1HG': ('Honda', 'Accord'),
        '1FT': ('Ford', 'F-150'),
        '1G1': ('Chevrolet', 'Camaro'),
        'WBA': ('BMW', '3 Series'),
        'WDD': ('Mercedes', 'C-Class'),
        'JTJ': ('Toyota', 'RAV4'),
        '5XYZ': ('Hyundai', 'Santa Fe'),
    }

    def __init__(self, make, model, year):
        if not self.is_valid_year(year, False):
            raise ValueError("Некорректный год выпуска")

        self.make = make
        self.model = model
        self.year = year

    def get_info(self):
        print(f"Make: {self.make}, Model: {self.model}, Year: {self.year}")

    @classmethod
    def from_vin(cls, vin):
        vin = vin.upper()

        if len(vin) != 17:
            raise ValueError("VIN должен содержать 17 символов!")

        wmi = vin[0:3]
        make, model = cls.MANUFACTURERS.get(wmi, ('Unknown', 'Unknown'))

        year_code = vin[9]
        year = cls.YEAR_CODES.get(year_code, 2026)

        return cls(make, model, year)

    @staticmethod
    def is_valid_year(year, notification = True):
        if 1886 <= year <= 2026:
            if notification:
                print("Год в допустимом диапозоне")
            return True
        else:
            if notification:
                print("Год вне допустимого диапозона")
            return False