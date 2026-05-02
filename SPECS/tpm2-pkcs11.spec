Name:           tpm2-pkcs11
Version:        1.9.2
Release:        1%{?dist}
Summary:        PKCS#11 implementation for TPM 2.0
Summary(ru):    Реализация PKCS#11 для TPM 2.0

License:        BSD-2-Clause
URL:            https://github.com/tpm2-software/tpm2-pkcs11
Source0:        https://github.com/tpm2-software/tpm2-pkcs11/releases/download/%{version}/tpm2-pkcs11-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  autoconf
BuildRequires:  autoconf-archive
BuildRequires:  automake
BuildRequires:  dbus
BuildRequires:  gcc
BuildRequires:  libcmocka-devel
BuildRequires:  libgcrypt-devel
BuildRequires:  libtool
BuildRequires:  libyaml-devel
BuildRequires:  make
BuildRequires:  openssl-devel
BuildRequires:  pkgconfig
BuildRequires:  python3-cryptography
BuildRequires:  python3-devel
BuildRequires:  python3-pip
BuildRequires:  python3-pyasn1-modules
BuildRequires:  python3-PyYAML
BuildRequires:  python3-setuptools
BuildRequires:  python3-wheel
BuildRequires:  sqlite-devel
BuildRequires:  tpm2-abrmd-devel
BuildRequires:  tpm2-pytss
BuildRequires:  tpm2-tools
BuildRequires:  tpm2-tss-devel

Requires:       libyaml
Requires:       openssl
Requires:       sqlite-libs
Requires:       tpm2-abrmd
Requires:       tpm2-pytss >= 2.2.1
Requires:       tpm2-tss

%description
TPM2-PKCS11 is an implementation of the PKCS#11 standard that uses a TPM 2.0 to
perform cryptographic operations, enabling PKCS#11-capable applications to use
TPM-backed key storage.

%description -l ru
TPM2-PKCS11 — реализация стандарта PKCS#11, использующая TPM 2.0 для выполнения
криптографических операций и безопасного хранения ключей для приложений с
поддержкой интерфейса PKCS#11.

%package        tools
Summary:        Tools for working with TPM2-PKCS11
Summary(ru):    Инструменты для работы с TPM2-PKCS11
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       python3
Requires:       python3-cryptography
Requires:       python3-PyYAML
Requires:       python3-pyasn1-modules
Requires:       tpm2-pytss >= 2.2.1
Requires:       tpm2-tools

%description -n %{name}-tools
Command-line tools for managing and using TPM2-PKCS11.

%description -l ru -n %{name}-tools
Утилиты командной строки для управления и использования TPM2-PKCS11.

%prep
%autosetup -n %{name}-%{version} -p1

%build
%configure \
    --enable-unit \
    --disable-ptool-checks

%make_build PACKAGE_VERSION=%{version}

pushd tools
%pyproject_wheel
popd

%install
%make_install

rm -f %{buildroot}%{_libdir}/pkgconfig/tpm2-pkcs11.pc

pushd tools
%pyproject_install
popd

%check
%make_build check

pushd tools
# RU: Запуск юнит-тестов Python без сети (как в исходном spec).
# EN: Run Python unit tests without network access (as in the original spec).
%{__python3} setup.py test
popd

%ldconfig_scriptlets

%files
%license LICENSE
%{_datadir}/p11-kit/modules/tpm2_pkcs11.module
%attr(0755,root,root) %{_libdir}/pkcs11/libtpm2_pkcs11.so.0
%attr(0755,root,root) %{_libdir}/pkcs11/libtpm2_pkcs11.so.0.0.0
%{_libdir}/pkcs11/libtpm2_pkcs11.so

%files -n %{name}-tools
%{_bindir}/tpm2_ptool
%{python3_sitelib}/tpm2_pkcs11_tools*
%{python3_sitelib}/tpm2_pkcs11_tools-*.dist-info/

%changelog
* Sat May 02 2026 NiceOS Team <support@niceos.ru> - 1.9.2-1
- EN: Update tpm2-pkcs11 to 1.9.2.
- EN: Backport upstream fixes for tpm2_ptool destroy, certificate lookup,
  multipart IV handling, and a memory leak.
- EN: Add support for importing persistent TPM2 keys with tpm2_ptool.
- RU: Обновление tpm2-pkcs11 до версии 1.9.2.
- RU: Подтянуты исправления upstream для tpm2_ptool destroy, поиска сертификата,
  обработки multipart IV и утечки памяти.
- RU: Добавлена поддержка импорта постоянных TPM2-ключей через tpm2_ptool.

* Tue Jan 13 2026 NiceOS Team <niceos@ncsgp.ru> - 1.9.1-1
- Initial build for NiceOS.