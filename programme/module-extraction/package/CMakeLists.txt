cmake_minimum_required(VERSION 3.22)
project(XnuvaPowRetarget LANGUAGES CXX)
include(GNUInstallDirs)
include(CMakePackageConfigHelpers)
include(CTest)
add_library(PowRetarget INTERFACE)
add_library(Xnuva::PowRetarget ALIAS PowRetarget)
target_compile_features(PowRetarget INTERFACE cxx_std_20)
target_include_directories(PowRetarget INTERFACE
  $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
  $<INSTALL_INTERFACE:${CMAKE_INSTALL_INCLUDEDIR}>)
if(BUILD_TESTING)
  add_executable(module_contract tests/contract.cpp)
  target_link_libraries(module_contract PRIVATE Xnuva::PowRetarget)
  # Assertions in the preserved contract must run in Release too.
  if(MSVC)
    target_compile_options(module_contract PRIVATE /UNDEBUG)
  else()
    target_compile_options(module_contract PRIVATE -UNDEBUG)
  endif()
  add_test(NAME XnuvaPowRetarget.contract COMMAND module_contract)
endif()
set(config_dir "${CMAKE_INSTALL_LIBDIR}/cmake/XnuvaPowRetarget")
install(TARGETS PowRetarget EXPORT XnuvaPowRetargetTargets)
install(DIRECTORY include/ DESTINATION ${CMAKE_INSTALL_INCLUDEDIR})
install(EXPORT XnuvaPowRetargetTargets NAMESPACE Xnuva:: DESTINATION "${config_dir}")
configure_package_config_file(cmake/Config.cmake.in
  "${CMAKE_CURRENT_BINARY_DIR}/XnuvaPowRetargetConfig.cmake"
  INSTALL_DESTINATION "${config_dir}")
install(FILES "${CMAKE_CURRENT_BINARY_DIR}/XnuvaPowRetargetConfig.cmake"
  DESTINATION "${config_dir}")
install(FILES COPYING DESTINATION "${CMAKE_INSTALL_DATADIR}/XnuvaPowRetarget")
