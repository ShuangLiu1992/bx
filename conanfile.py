from conan import ConanFile
import conan.tools.files
from conan.tools.cmake import CMake, CMakeToolchain
import os


class BXCConan(ConanFile):
    name = "bx"
    settings = "os", "compiler", "build_type", "arch"
    generators = "CMakeDeps"
    exports_sources = "CMakeLists.txt"
    options = {"shared": [True, False], "fPIC": [True, False], "debug_info": [True, False]}
    default_options = {"shared": False, "fPIC": True, "debug_info": False}

    def export_sources(self):
        conan.tools.files.copy(self, "*", self.recipe_folder, self.export_sources_folder)

    def generate(self):
        tc = CMakeToolchain(self)
        tc.presets_prefix = f"{self.settings.os}_{self.settings.build_type}_{self.settings.arch}"
        tc.preprocessor_definitions["BX_CONFIG_DEBUG"] = self.options.debug_info
        if self.settings.compiler == "msvc":
            tc.variables["IS_MSVC"] = True
        if self.settings.os == "Macos":
            tc.variables["IS_MACOS"] = True
        if self.settings.os == "iOS":
            tc.variables["IS_IOS"] = True
        tc.generate()

    def build(self):
        cmake = CMake(self)
        cmake.configure()
        cmake.build()
        cmake.install()

    def package(self):
        src_folder = os.path.join(self.folders.base_source, "include")
        inc_folder = os.path.join(self.package_folder, "include")
        conan.tools.files.copy(self, "*.h", src_folder, inc_folder)
        conan.tools.files.copy(self, "*.inl", src_folder, inc_folder)

    def package_info(self):
        self.cpp_info.defines = [f"BX_CONFIG_DEBUG={1 if self.options.debug_info else 0}"]
        if self.settings.compiler == "msvc":
            self.cpp_info.includedirs = ["include", "include/compat/msvc"]
            self.cpp_info.cxxflags = ["/Zc:__cplusplus"]
            self.cpp_info.cflags = ["/Zc:__cplusplus"]
        if self.settings.os == "Macos":
            self.cpp_info.includedirs = ["include", "include/compat/osx"]
        if self.settings.os == "iOS":
            self.cpp_info.includedirs = ["include", "include/compat/ios"]
        if self.settings.os == "Linux":
            self.cpp_info.system_libs = ["dl"]
            self.cpp_info.includedirs = ["include", "include/compat/linux/"]
        self.cpp_info.libs = conan.tools.files.collect_libs(self)
