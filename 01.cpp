#include <iostream>
#include <iomanip>

class TemperatureConverter {
private:
    double celsius;
    double fahrenheit;

public:
    TemperatureConverter(double c) : celsius(c) {
        fahrenheit = (celsius * 9/5) + 32;
    }

    double getCelsius() const {
        return celsius;
    }

    double getFahrenheit() const {
        return fahrenheit;
    }

    void display() const {
        std::cout << std::fixed << std::setprecision(2);
        std::cout << celsius << "°C = " << fahrenheit << "°F\n";
    }
};

int main() {
    double temp;

    std::cout << "Enter temperature in Celsius: ";
    std::cin >> temp;

    TemperatureConverter converter(temp);
    converter.display();

    return 0;
}