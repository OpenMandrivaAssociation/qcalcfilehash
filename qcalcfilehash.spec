Summary:	Hash calculator
Name:		qcalcfilehash
Version:	1.1.1
Release:	2
License:	GPLv3+
Group:		File tools
Url:		https://bitbucket.org/admsasha/qcalcfilehash
Source0:	https://bitbucket.org/admsasha/QCalcFileHash/downloads/%{name}-%{version}.tar.gz
Patch0:		qcalcfilehash-1.1.1-openssl4.patch

BuildRequires:	qt5-linguist-tools
BuildRequires:  qt5-macros
BuildRequires:  qmake5
BuildRequires:	pkgconfig(openssl)
BuildRequires:	pkgconfig(Qt5Core)
BuildRequires:	pkgconfig(Qt5Gui)
BuildRequires:	pkgconfig(Qt5Widgets)

%description
Hash calculator (SHA1, SHA-224, SHA-256, SHA-384, SHA-512, MD5, CRC32, CRC8).

%files
%doc README.md
%{_bindir}/%{name}
%{_datadir}/applications/%{name}.desktop
%{_datadir}/%{name}/
%{_iconsdir}/hicolor/*/apps/%{name}.png

#----------------------------------------------------------------------------

%prep
%setup -q
%patch 0 -p1

%build
%qmake_qt5
%make

%install
%make_install INSTALL_ROOT=%{buildroot}
