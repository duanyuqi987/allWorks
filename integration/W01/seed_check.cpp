#include <charconv>
#include <cstdint>
#include <iostream>
#include <string_view>

int main(int argc, char** argv) {
    if (argc != 2) {
        std::cerr << "expected one unsigned seed\n";
        return 2;
    }
    const std::string_view text(argv[1]);
    std::uint32_t seed = 0;
    const auto [end, error] = std::from_chars(text.data(), text.data() + text.size(), seed);
    if (error != std::errc{} || end != text.data() + text.size()) {
        std::cerr << "invalid seed\n";
        return 2;
    }
    std::cout << seed << '\n';
    return 0;
}
