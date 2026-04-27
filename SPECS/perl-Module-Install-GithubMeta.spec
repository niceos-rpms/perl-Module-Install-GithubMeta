Name:           perl-Module-Install-GithubMeta
Version:        0.30
Release:        1%{?dist}
Summary:        GitHub meta information for Module::Install
Summary(ru):    Метаданные GitHub для Module::Install
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Module-Install-GithubMeta
Source0:        https://cpan.metacpan.org/authors/id/B/BI/BINGOS/Module-Install-GithubMeta-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(Config)
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.42
BuildRequires:  perl(Module::Install) >= 0.85

Requires:       perl(Module::Install) >= 0.85

%{?perl_default_filter}

%description
Module::Install::GithubMeta is a Module::Install extension that adds GitHub repository metadata to META.yml. It detects when a distribution is under git version control and when the 'origin' remote points to GitHub, then sets the 'repository' and 'homepage' metadata accordingly.

%description -l ru
Module::Install::GithubMeta — расширение для Module::Install, добавляющее в META.yml метаданные GitHub. Оно определяет, что исходники находятся под git, и что remote 'origin' указывает на GitHub, после чего автоматически выставляет поля 'repository' и 'homepage'.

%prep
%autosetup -n Module-Install-GithubMeta-%{version}

# RU: Приводим README к UTF-8, если он в другой кодировке.
# EN: Convert README to UTF-8 if it is in another encoding.
enc="$(file --mime-encoding --brief README)"
if [ "$enc" != "utf-8" ] && [ "$enc" != "us-ascii" ]; then
    iconv -f "$enc" -t UTF-8 < README > README.utf8 && mv -f README.utf8 README
fi

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
%{__make} pure_install DESTDIR=%{buildroot}

find %{buildroot} -type f -name perllocal.pod -delete
%perl_process_packlist
find %{buildroot} -type f -name '*.bs' -size 0 -delete
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%files -f %{name}.files
%license LICENSE
%doc README

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 0.30-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
