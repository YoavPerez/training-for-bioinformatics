cmake_minimum_required(VERSION 3.20)
project(units_exercise LANGUAGES CXX)

find_package(Eigen3 3.4 REQUIRED NO_MODULE)

add_library(units src/units.cpp)
target_include_directories(units PUBLIC ${CMAKE_CURRENT_SOURCE_DIR}/include)
target_link_libraries(units PUBLIC Eigen3::Eigen)
target_compile_features(units PUBLIC cxx_std_17)
target_compile_options(units PRIVATE -Wall -Wextra)

add_executable(units_demo app/main.cpp)
target_link_libraries(units_demo PRIVATE units)

enable_testing()
add_executable(test_units tests/test_units.cpp)
target_link_libraries(test_units PRIVATE units)
add_test(NAME test_units COMMAND test_units)
