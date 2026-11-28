Name:       opt-qt5-adwaita-qt-decoration

%global qt_version 5.15.9

Summary:    Adwaita themed wayland decorations for qt
Version:    0.1.20181214
Release:    0
License:    LGPLv3
URL:        https://github.com/leidav/adwaita-qt-decoration
Source0:    %{name}-%{version}.tar.gz

Patch1:     qt515-xkbcommonprivate.patch
Patch2:     qt515-wayland-edges.patch

# filter qml provides
%global __provides_exclude_from ^%{_opt_qt5_archdatadir}/qml/.*\\.so$
%{?opt_qt5_default_filter}

Requires(post): /sbin/ldconfig
Requires(postun): /sbin/ldconfig
%{?_opt_qt5:Requires: %{_opt_qt5}%{?_isa} = %{_opt_qt5_version}}
BuildRequires:  pkgconfig
BuildRequires:  cmake
BuildRequires:  opt-qt5-qtbase-devel >= %{qt_version}
BuildRequires:  opt-qt5-qtbase-private-devel >= %{qt_version}
BuildRequires:  opt-qt5-qtbase-static >= %{qt_version}
BuildRequires:  opt-qt5-qtwayland-devel >= %{qt_version}
# Core Gui Widgets WaylandClient
# BuildRequires:  pkgconfig(Qt5Gui)
# BuildRequires:  pkgconfig(Qt5Widgets)
# BuildRequires:  pkgconfig(Qt5WaylandClient)

# needed by WaylandClient
BuildRequires:  pkgconfig(wayland-client)
# BuildRequires:  cmake(Qt5XkbCommonSupport)

%description
%{summary}.

%if 0%{?_chum}
Title: opt-qt5-adwaita-qt-decoration
PackagedBy: nephros
PackageIcon: https://avatars.githubusercontent.com/u/1909550?s=256&v=4
Custom:
  Repo: https://github.com/leidav/adwaita-qt-decoration
  PackagingRepo: https://github.com/sailfishos-chum/adwaita-qt-decoration
Categories:
 - Library
%endif


%prep
%autosetup -p1 -n %{name}-%{version}/upstream

%build
export QTDIR=%{_opt_qt5_prefix}
touch .git

mkdir -p build
cd build

export CMAKE_PREFIX_PATH=%{_opt_qt5_prefix}
cmake .. \
    -DCMAKE_INSTALL_PREFIX=%{_opt_qt5_prefix}

%make_build


%install
cd build
%make_install


%post -p /sbin/ldconfig

%postun -p /sbin/ldconfig

%files
%license LICENSE
%{_opt_qt5_libdir}/*.so.*
