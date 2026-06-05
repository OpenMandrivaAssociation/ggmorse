%define libname %mklibname ggmorse
%define devname %mklibname ggmorse -d
%define sourcedate 20260122
%define gitcommit 8fb433d

Name:		ggmorse
Version:	0^%{sourcedate}git%{gitcommit}
Release:	2
Summary:	Morse code decoding library
URL:		https://github.com/ggerganov/ggmorse
License:	MIT
Group:		System/Libraries
#Source0:	https://github.com/ggerganov/ggmorse/archive/%%{version}/%%{name}-%%{version}.tar.gz
Source0:	ggmorse-%{sourcedate}-%{gitcommit}.tar.zst

BuildSystem:	cmake
BuildOption(prep):	-p1
BuildOption:	-DCMAKE_INSTALL_PREFIX="%{_prefix}"
BuildOption:	-DCMAKE_INSTALL_LIBDIR="%{_libdir}"
BuildOption:	-DCMAKE_POLICY_VERSION_MINIMUM=3.5
BuildOption:	-DCMAKE_BUILD_TYPE="RelWithDebInfo"
BuildOption:	-DGGMORSE_BUILD_EXAMPLES=ON
BuildOption:	-DGGMORSE_SUPPORT_SDL2=OFF
BuildRequires:	cmake
BuildRequires:	glibc-devel
BuildRequires:	ninja
BuildRequires:	pkgconfig(sdl2)

%description
Morse code decoding library.

%package -n %{libname}
Summary:	Morse code decoding library
Group:		System/Libraries
Provides:	%{libname} = %{version}-%{release}
Provides:	lib%{name} = %{version}-%{release}

%description -n %{libname}
Morse code decoding library.

%package -n %{devname}
Summary:	Development files for %{name}
Group:		Development/C
Requires:	%{libname} = %{EVRD}
Provides: %{devname} = %{version}-%{release}
Provides: %{name}-devel = %{version}-%{release}

%description -n %{devname}
Development files (Headers etc.) for %{name}.

%prep -a
# remove third-party vendored packages and examples requiring them
rm -rf examples/ggmorse-gui/
rm -rf examples/third-party/imgui/
# also remove them from exmaples/CMakeLists
sed -i '/add_subdirectory(third-party)/d' examples/CMakeLists.txt

%files
%{_bindir}/ggmorse{-from-file,-to-file}

%files -n %{libname}
%{_libdir}/libggmorse.so
%{_libdir}/libggmorse-common.so

%files -n %{devname}
%{_includedir}/%{name}/%{name}.h
