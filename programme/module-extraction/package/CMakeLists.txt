cmake_minimum_required(VERSION 3.22)
project(XnuvaPowTransition LANGUAGES CXX)
include(GNUInstallDirs)
include(CMakePackageConfigHelpers)
include(CTest)
add_library(PowTransition INTERFACE)
add_library(Xnuva::PowTransition ALIAS PowTransition)
target_compile_features(PowTransition INTERFACE cxx_std_20)
target_include_directories(PowTransition INTERFACE
  $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
  $<INSTALL_INTERFACE:${CMAKE_INSTALL_INCLUDEDIR}>)
if(BUILD_TESTING)
  add_executable(module_contract tests/contract.cpp)
  target_link_libraries(module_contract PRIVATE Xnuva::PowTransition)
  # Assertions in the preserved contract must run in Release too.
  if(MSVC)
    target_compile_options(module_contract PRIVATE /UNDEBUG)
  else()
    target_compile_options(module_contract PRIVATE -UNDEBUG)
  endif()
  add_test(NAME XnuvaPowTransition.contract COMMAND module_contract)
endif()
set(config_dir "${CMAKE_INSTALL_LIBDIR}/cmake/XnuvaPowTransition")
install(TARGETS PowTransition EXPORT XnuvaPowTransitionTargets)
install(DIRECTORY include/ DESTINATION ${CMAKE_INSTALL_INCLUDEDIR})
install(EXPORT XnuvaPowTransitionTargets NAMESPACE Xnuva:: DESTINATION "${config_dir}")
configure_package_config_file(cmake/Config.cmake.in
  "${CMAKE_CURRENT_BINARY_DIR}/XnuvaPowTransitionConfig.cmake"
  INSTALL_DESTINATION "${config_dir}")
install(FILES "${CMAKE_CURRENT_BINARY_DIR}/XnuvaPowTransitionConfig.cmake"
  DESTINATION "${config_dir}")
install(FILES COPYING DESTINATION "${CMAKE_INSTALL_DATADIR}/XnuvaPowTransition")
