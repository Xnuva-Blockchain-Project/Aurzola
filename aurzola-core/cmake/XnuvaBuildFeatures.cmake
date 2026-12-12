# SPDX-License-Identifier: MIT
# Generic user-facing feature controls. Internal native guards are retained
# until the corresponding integration batches are reviewed.
foreach(pair IN ITEMS
    "AURZOLA_ENABLE_QUANTUMSHIELD|XNUVA_ENABLE_QUANTUMSHIELD"
    "AURZOLA_NATIVE_CPU_MINING|XNUVA_NATIVE_CPU_MINING")
  string(REPLACE "|" ";" names "${pair}")
  list(GET names 0 old)
  list(GET names 1 new)
  if(DEFINED ${old})
    if(DEFINED ${new})
      if((${old} AND NOT ${new}) OR (${new} AND NOT ${old}))
        message(FATAL_ERROR "Conflicting legacy and generic feature settings: ${old}, ${new}")
      endif()
    else()
      set(${new} "${${old}}" CACHE BOOL "Migrated feature option")
    endif()
    message(DEPRECATION "Use ${new} instead of ${old}; remove the legacy cache key when changing the setting.")
  endif()
endforeach()
if(DEFINED TAO_ENABLE_RANDOMX OR DEFINED FETCHCONTENT_SOURCE_DIR_TAOX_SHARED_RANDOMX_FOUNDATION)
  message(FATAL_ERROR "Obsolete RandomX build options. Use XNUVA_ENABLE_RANDOMX and FETCHCONTENT_SOURCE_DIR_XNUVA_SHARED_RANDOMX_FOUNDATION.")
endif()

option(XNUVA_ENABLE_RANDOMX "Build the pinned RandomX engine." ON)
option(XNUVA_NATIVE_CPU_MINING "Build in-process CPU mining." ON)
option(XNUVA_ENABLE_QUANTUMSHIELD "Build Profundus candidate modules; no consensus activation." ON)
option(XNUVA_SHARED_LOCALISATION "Use the pinned independent XNUVA localisation module." ON)
option(AURZOLA_BUILD_PREFLIGHT "Require the intended full development qualification build profile." OFF)
option(AURZOLA_PRODUCTION_CANDIDATE "Declare a qualified production candidate." OFF)

if(AURZOLA_PRODUCTION_CANDIDATE)
  message(FATAL_ERROR "Aurzola production hold: historical continuity, RandomX transition, native Quantum Shield and integrated operational acceptance remain unqualified.")
endif()
if(XNUVA_NATIVE_CPU_MINING AND NOT XNUVA_ENABLE_RANDOMX)
  message(FATAL_ERROR "Native CPU mining requires pinned RandomX support.")
endif()

# Invoke after all effective target options, including fuzz adjustments,
# have been resolved. This checks configuration, not runtime or provenance.
function(xnuva_aurzola_check_build_profile)
  if(NOT AURZOLA_BUILD_PREFLIGHT)
    return()
  endif()
  foreach(required IN ITEMS BUILD_DAEMON BUILD_CLI BUILD_GUI ENABLE_WALLET
      BUILD_WALLET_TOOL XNUVA_ENABLE_RANDOMX XNUVA_NATIVE_CPU_MINING
      XNUVA_ENABLE_QUANTUMSHIELD XNUVA_SHARED_LOCALISATION)
    if(NOT ${required})
      message(FATAL_ERROR "Aurzola build preflight requires ${required}=ON")
    endif()
  endforeach()
  if(NOT WIN32 AND NOT ENABLE_IPC)
    message(FATAL_ERROR "Aurzola build preflight requires ENABLE_IPC=ON on supported non-Windows targets")
  endif()
  message(STATUS "Aurzola build profile checks passed; compilation and production qualification remain outstanding.")
endfunction()
