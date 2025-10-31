#
# Conditional build:
%bcond_without	tests	# unit tests

Summary:	RFC 6570 URI Template Processor
Summary(pl.UTF-8):	Procesor szablonów URI RFC 6570
Name:		python3-uri-template
Version:	1.3.0
Release:	1
License:	MIT
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/uri-template/
Source0:	https://files.pythonhosted.org/packages/source/u/uri-template/uri-template-%{version}.tar.gz
# Source0-md5:	d8798bfcb3307481edd207fdc6743ff0
URL:		https://pypi.org/project/uri-template/
BuildRequires:	python3-build
BuildRequires:	python3-installer
BuildRequires:	python3-modules >= 1:3.7
BuildRequires:	python3-setuptools
BuildRequires:	python3-setuptools_scm
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 2.044
Requires:	python3-modules >= 1:3.7
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
This packages implements URI Template expansion in strict adherence to
RFC 6570, but adds a few extensions.

%description -l pl.UTF-8
Ten pakiet implementuje rozwijanie szablonów URI ściśle zgodnie z RFC
6570, ale dodaje kilka rozszerzeń.

%package apidocs
Summary:	API documentation for Python uri_template module
Summary(pl.UTF-8):	Dokumentacja API modułu Pythona uri_template
Group:		Documentation

%description apidocs
API documentation for Python uri_template module.

%description apidocs -l pl.UTF-8
Dokumentacja API modułu Pythona uri_template.

%prep
%setup -q -n uri-template-%{version}

%build
%py3_build_pyproject

%if %{with tests}
%{__python3} test.py
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install_pyproject

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc LICENSE README.md
%{py3_sitescriptdir}/uri_template
%{py3_sitescriptdir}/uri_template-%{version}.dist-info
