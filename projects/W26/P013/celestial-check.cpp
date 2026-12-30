#include <cmath>
#include <iomanip>
#include <iostream>
#include <locale>
#include <sstream>
#include <string>

#include "CelestialTests.hpp"

namespace {

using namespace msr::airlib;

constexpr char example[] = "2018-February-22 15:24:00";
constexpr char numeric_format[] = "%Y-%m-%d %H:%M:%S";
constexpr char spelled_format[] = "%Y-%B-%d %H:%M:%S";

// Test the actual parse status and output both public fixture coordinates.
void PrintParsedCoordinates() {
    std::tm original{};
    std::istringstream numeric_stream(example);
    numeric_stream.imbue(std::locale::classic());
    numeric_stream >> std::get_time(&original, numeric_format);

    std::tm spelled{};
    std::istringstream spelled_stream(example);
    spelled_stream.imbue(std::locale::classic());
    spelled_stream >> std::get_time(&spelled, spelled_format);
    if (!numeric_stream.fail() || spelled_stream.fail()) {
        throw std::runtime_error("Unexpected date parse outcome");
    }

    const auto timestamp = std::mktime(&spelled);
    if (timestamp == -1) {
        throw std::runtime_error("Date conversion to epoch failed");
    }
    const auto sun = EarthCelestial::getSunCoordinates(timestamp, 47.673988, -122.121513);
    const auto moon = EarthCelestial::getMoonCoordinates(timestamp, 47.673988, -122.121513);
    const auto moon_phase = EarthCelestial::getMoonPhase(timestamp);
    std::cout << std::fixed << std::setprecision(4) << "numeric_parse_rejected=1 spelled_parse_ok=1"
              << " epoch=" << timestamp << " sun_altitude_deg=" << sun.altitude
              << " moon_altitude_deg=" << moon.altitude << " moon_fraction=" << moon_phase.fraction << '\n';
}

}  // namespace

int main() {
    try {
        PrintParsedCoordinates();
        msr::airlib::CelestialTest().run();
        std::cout << "official_celestial_assertions_passed=3\n";
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
