Name:           stratis-cli
Version:        V
Release:        D%{?dist}
Summary:        Command-line tool for interacting with the Stratis daemon

License:        Apache-2.0
URL:            https://github.com/stratis-storage/stratis-cli
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz

# Store __pythondist_requires original command so that it can be invoked by a wrapper
# script after the stratis-cli source has been made available.
%global __stratis_cli_pythondist_requires_orig %{__pythondist_requires}
%global __pythondist_requires %{_builddir}/find-requires-stratis-cli

BuildRequires:  python3-devel
BuildRequires:  %{_bindir}/a2x

# Exclude the same arches for stratis-cli as are excluded for stratisd
%if 0%{?rhel}
ExcludeArch:    i686
%endif
BuildArch:      noarch

%description
Stratis-cli test build.  This package should not be used in production

%prep
%autosetup

# Modify __pythondist_requires so that it adds stratisd to the auto-generated list of
# Python dependencies.
cat > %{__pythondist_requires} <<'FIND_REQUIRES_EOF'
#!/bin/sh
%{__stratis_cli_pythondist_requires_orig} "$@"
FIND_REQUIRES_EOF
echo "(stratisd >= $(python3 -c "import sys; ns = {}; exec(open('src/stratis_cli/_version.py').read(), ns); print(ns['minimum_stratisd_version'])") with stratisd < 4.0.0)" >> %{__pythondist_requires}
chmod +x %{__pythondist_requires}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel
a2x -f manpage docs/stratis.txt

%install
%pyproject_install
%pyproject_save_files -l stratis_cli
%{__install} -Dpm0644 -t %{buildroot}%{_mandir}/man8 docs/stratis.8

%check
%pyproject_check_import

%files -f %{pyproject_files}
%doc README.rst
%{_bindir}/stratis
%{_mandir}/man8/stratis.8*

%changelog
* Fri Mar 22 2233 Stratis Team <stratis-team@redhat.com> - 77.77.77-77
- Update to 77.77.77-77
