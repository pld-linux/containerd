Summary:	An open and reliable container runtime
Name:		containerd
Version:	2.3.2
Release:	1
License:	Apache v2.0
Group:		Applications
Source0:	https://github.com/containerd/containerd/archive/v%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	336dc00c1e4d049b1e1c2b05c16f6535
Patch0:		systemd.patch
URL:		https://containerd.io/
BuildRequires:	golang >= 1.26.3
BuildRequires:	linux-libc-headers >= 7:4.12
BuildRequires:	rpmbuild(macros) >= 2.009
Requires:	runc >= 1.1.13
ExclusiveArch:	%go_arches
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%undefine		_debugsource_packages

%description
containerd is an industry-standard container runtime with an emphasis
on simplicity, robustness and portability. It is available as a daemon
for Linux and Windows, which can manage the complete container
lifecycle of its host system: image transfer and storage, container
execution and supervision, low-level storage and network attachments,
etc.

%prep
%setup -q
%patch -P0 -p1

%build
%{__make} binaries \
	VERSION="%{version}"

%install
rm -rf $RPM_BUILD_ROOT

install -d $RPM_BUILD_ROOT%{systemdunitdir}

%{__make} install \
	DESTDIR="$RPM_BUILD_ROOT" \
	PREFIX="%{_prefix}"

cp -p containerd.service $RPM_BUILD_ROOT%{systemdunitdir}

%clean
rm -rf $RPM_BUILD_ROOT

%post
%systemd_post containerd.service

%preun
%systemd_preun containerd.service

%postun
%systemd_reload

%triggerpostun -- %{name} < 1.6.0-2
%systemd_trigger containerd.service

%files
%defattr(644,root,root,755)
%doc {ADOPTERS,BUILDING,README,RELEASES,ROADMAP,SCOPE}.md
%attr(755,root,root) %{_bindir}/containerd
%attr(755,root,root) %{_bindir}/containerd-shim-runc-v2
%attr(755,root,root) %{_bindir}/containerd-stress
%attr(755,root,root) %{_bindir}/ctr
%{systemdunitdir}/containerd.service
