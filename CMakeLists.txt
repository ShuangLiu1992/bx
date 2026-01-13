cmake_minimum_required(VERSION 3.15)

project(bx)

add_library(${PROJECT_NAME})
target_sources(${PROJECT_NAME} PRIVATE
        ./src/allocator.cpp
        ./src/bounds.cpp
        ./src/bx.cpp
        ./src/commandline.cpp
        ./src/crtnone.cpp
        ./src/debug.cpp
        ./src/dtoa.cpp
        ./src/easing.cpp
        ./src/file.cpp
        ./src/filepath.cpp
        ./src/hash.cpp
        ./src/math.cpp
        ./src/mutex.cpp
        ./src/os.cpp
        ./src/process.cpp
        ./src/semaphore.cpp
        ./src/settings.cpp
        ./src/sort.cpp
        ./src/string.cpp
        ./src/thread.cpp
        ./src/timer.cpp
        ./src/url.cpp
        )
target_include_directories(${PROJECT_NAME} PRIVATE ./include/)
target_include_directories(${PROJECT_NAME} PRIVATE ./3rdparty/)
if (CMAKE_SYSTEM_NAME STREQUAL "Windows")
    target_include_directories(${PROJECT_NAME} PUBLIC ./include/compat/msvc)
    if (CMAKE_CXX_COMPILER_ID STREQUAL "MSVC")
        target_compile_options(${PROJECT_NAME} PUBLIC /Zc:__cplusplus)
        target_compile_options(${PROJECT_NAME} PUBLIC /Zc:preprocessor)
    endif ()
    target_compile_definitions(${PROJECT_NAME} PUBLIC -D__STDC_FORMAT_MACROS)
endif ()
if (CMAKE_SYSTEM_NAME STREQUAL "Darwin")
    target_include_directories(${PROJECT_NAME} PUBLIC ./include/compat/osx)
endif()
if (CMAKE_SYSTEM_NAME STREQUAL "iOS")
    target_include_directories(${PROJECT_NAME} PUBLIC ./include/compat/ios)
endif()
if (CMAKE_SYSTEM_NAME STREQUAL "Linux")
    target_link_libraries(${PROJECT_NAME} PUBLIC dl)
endif ()

install(TARGETS ${PROJECT_NAME}
    RUNTIME DESTINATION ${CMAKE_INSTALL_BINDIR}
    LIBRARY DESTINATION ${CMAKE_INSTALL_LIBDIR}
    ARCHIVE DESTINATION ${CMAKE_INSTALL_LIBDIR}
    INCLUDES DESTINATION ${CMAKE_INSTALL_INCLUDEDIR}
    PUBLIC_HEADER DESTINATION ${CMAKE_INSTALL_INCLUDEDIR}
)