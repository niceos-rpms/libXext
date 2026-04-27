%bcond_with     32bit

Name:           libXext
Version:        1.3.6
Release:        1%{?dist}
Summary:        X11 extensions library
Summary(ru):    Библиотека расширений X11
License:        MIT
URL:            http://www.x.org/
Source0:        http://ftp.x.org/pub/individual/lib/%{name}-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  libX11-devel

Requires:       freetype2
Requires:       libX11

%description
libXext provides common X11 protocol extensions used by many X applications.
It includes functionality for a range of X extensions that complement the core
X11 protocol.

%description -l ru
libXext предоставляет набор распространённых расширений протокола X11, которые
используются многими X-приложениями. Библиотека содержит функциональность для
различных расширений, дополняющих базовый протокол X11.

%package devel
Summary:        Development files for the libXext library
Summary(ru):    Файлы разработки для библиотеки libXext
Requires:       %{name} = %{version}-%{release}
Requires:       freetype2-devel
Requires:       libX11-devel

Provides:       pkgconfig(xext)

%description -n %{name}-devel
The %{name}-devel package contains the header files and development libraries
required to build applications that use libXext.

%description -l ru -n %{name}-devel
Подпакет %{name}-devel содержит заголовочные файлы и библиотеки разработки,
необходимые для сборки приложений, использующих расширения X11 (libXext).

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -p1

%build
mkdir -pv build64
pushd build64 
%configure64 --disable-static
%make_build
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
%configure32 --disable-static --enable-malloc0returnsnull
%make_build
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif

find %{buildroot} -name '*.la' -delete

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%defattr(-,root,root)
%{_libdir}/*.so.*

%files devel
%defattr(-,root,root)
%{_includedir}/*
%{_libdir}/pkgconfig
%{_libdir}/*.so
%{_datadir}/*

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 1.3.6-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
