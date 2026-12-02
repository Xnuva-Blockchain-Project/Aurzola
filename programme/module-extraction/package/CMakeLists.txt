cmake_minimum_required(VERSION 3.22)
project(XnuvaPowSeedTracker LANGUAGES CXX)
include(GNUInstallDirs)
include(CMakePackageConfigHelpers)
include(CTest)
find_package(XnuvaPowTransition CONFIG REQUIRED)
add_library(PowSeedTracker INTERFACE)
add_library(Xnuva::PowSeedTracker ALIAS PowSeedTracker)
target_compile_features(PowSeedTracker INTERFACE cxx_std_20)
target_include_directories(PowSeedTracker INTERFACE
  $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
  $<INSTALL_INTERFACE:${CMAKE_INSTALL_INCLUDEDIR}>)
target_link_libraries(PowSeedTracker INTERFACE Xnuva::PowTransition)
if(BUILD_TESTING)
  add_executable(module_contract tests/contract.cpp)
  target_link_libraries(module_contract PRIVATE Xnuva::PowSeedTracker)
  # Assertions in the preserved contract must run in Release too.
  if(MSVC)
    target_compile_options(module_contract PRIVATE /UNDEBUG)
  else()
    target_compile_options(module_contract PRIVATE -UNDEBUG)
  endif()
  add_test(NAME XnuvaPowSeedTracker.contract COMMAND module_contract)
endif()
set(config_dir "${CMAKE_INSTALL_LIBDIR}/cmake/XnuvaPowSeedTracker")
install(TARGETS PowSeedTracker EXPORT XnuvaPowSeedTrackerTargets)
install(DIRECTORY include/ DESTINATION ${CMAKE_INSTALL_INCLUDEDIR})
install(EXPORT XnuvaPowSeedTrackerTargets NAMESPACE Xnuva:: DESTINATION "${config_dir}")
configure_package_config_file(cmake/Config.cmake.in
  "${CMAKE_CURRENT_BINARY_DIR}/XnuvaPowSeedTrackerConfig.cmake"
  INSTALL_DESTINATION "${config_dir}")
install(FILES "${CMAKE_CURRENT_BINARY_DIR}/XnuvaPowSeedTrackerConfig.cmake"
  DESTINATION "${config_dir}")
install(FILES COPYING DESTINATION "${CMAKE_INSTALL_DATADIR}/XnuvaPowSeedTracker")
