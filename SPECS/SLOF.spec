%define GITDATE        20150313
%define GITCOMMIT      c89b0df

%global debug_package %{nil}

Name:       SLOF
Version:    %{GITDATE}
Release:    5.git%{GITCOMMIT}%{?dist}
Summary:    Slimline Open Firmware
Group:      Applications/Emulators
License:    BSD
URL:        http://www.openfirmware.info/SLOF

Source0: http://batcave.lab.eng.brq.redhat.com/www/SLOF-%{GITCOMMIT}.tar.bz2

Patch0002: 0002-Update-build-to-RHEL-7.2.patch
# For bz#1212256 - [Power KVM] Grub interface of guest response slow
Patch3: slof-fbuffer-simplify-address-computations-in-fb8-toggle-.patch
# For bz#1212256 - [Power KVM] Grub interface of guest response slow
Patch4: slof-fbuffer-introduce-the-invert-region-helper.patch
# For bz#1212256 - [Power KVM] Grub interface of guest response slow
Patch5: slof-fbuffer-introduce-the-invert-region-x-helper.patch
# For bz#1226264 - Remove FlashingSLOF.pdf
Patch6: slof-spec-Remove-FlashingSLOF.pdf.patch
# For bz#1237052 - Curser movement issue - the curser would move right and left before get its position in grub interface of a qemu-kvm guest
Patch7: slof-fbuffer-Improve-invert-region-helper.patch
# For bz#1237052 - Curser movement issue - the curser would move right and left before get its position in grub interface of a qemu-kvm guest
Patch8: slof-fbuffer-Use-a-smaller-cursor.patch
# For bz#1237052 - Curser movement issue - the curser would move right and left before get its position in grub interface of a qemu-kvm guest
Patch9: slof-terminal-Disable-the-terminal-write-trace-by-default.patch
# For bz#1237052 - Curser movement issue - the curser would move right and left before get its position in grub interface of a qemu-kvm guest
Patch10: slof-fbuffer-Precalculate-line-length-in-bytes.patch
# For bz#1237052 - Curser movement issue - the curser would move right and left before get its position in grub interface of a qemu-kvm guest
Patch11: slof-fbuffer-Implement-MRMOVE-as-an-accelerated-primitive.patch
# For bz#1237052 - Curser movement issue - the curser would move right and left before get its position in grub interface of a qemu-kvm guest
Patch12: slof-fbuffer-Implement-RFILL-as-an-accelerated-primitive.patch
# For bz#1237052 - Curser movement issue - the curser would move right and left before get its position in grub interface of a qemu-kvm guest
Patch13: slof-Add-missing-half-word-access-case-to-_FASTRMOVE-and-.patch
# For bz#1263039 - SLOF doesn't allow enough room for CAS response with large maxmem
Patch14: slof-cas-Increase-FDT-buffer-size-to-accomodate-larger-ib.patch
# For bz#1250326 - vfio device can't be hot unplugged on powerpc guest
Patch15: slof-pci-Use-QEMU-created-PCI-device-nodes.patch

BuildArch: noarch

BuildRequires:  binutils
BuildRequires:  perl(Data::Dumper)

%description
Slimline Open Firmware (SLOF) is initialization and boot source code
based on the IEEE-1275 (Open Firmware) standard, developed by
engineers of the IBM Corporation.

The SLOF source code provides illustrates what's needed to initialize
and boot Linux or a hypervisor on the industry Open Firmware boot
standard.

Note that you normally wouldn't need to install this package
separately.  It is a dependency of qemu-system-ppc64.

%prep
%setup -q -n SLOF-%{GITCOMMIT}

%patch0002 -p1
%patch3 -p1
%patch4 -p1
%patch5 -p1
%patch6 -p1
%patch7 -p1
%patch8 -p1
%patch9 -p1
%patch10 -p1
%patch11 -p1
%patch12 -p1
%patch13 -p1
%patch14 -p1
%patch15 -p1

%build
export CROSS=""

# Workaround for problems on the TPS machines.  They have a
# environment variable called "RELEASE" which somehow confuses the
# SLOF Makefiles which also use a variable named RELEASE.
unset RELEASE

make qemu %{?_smp_mflags} V=2

%install
mkdir -p $RPM_BUILD_ROOT%{_datadir}/qemu-kvm
install -c -m 0644 boot_rom.bin $RPM_BUILD_ROOT%{_datadir}/qemu-kvm/slof.bin

%files
%doc LICENSE
%doc README
%dir %{_datadir}/qemu-kvm
%{_datadir}/qemu-kvm/slof.bin

%changelog
* Fri Sep 18 2015 Miroslav Rezanina <mrezanin@redhat.com> - 20150313-5.gitc89b0df.el7
- slof-pci-Use-QEMU-created-PCI-device-nodes.patch [bz#1250326]
- Resolves: bz#1250326
  (vfio device can't be hot unplugged on powerpc guest)

* Wed Sep 16 2015 Miroslav Rezanina <mrezanin@redhat.com> - 20150313-4.gitc89b0df.el7
- slof-cas-Increase-FDT-buffer-size-to-accomodate-larger-ib.patch [bz#1263039]
- slof-Downstream-only-Correctly-set-ibm-my-drc-index.patch [bz#1250326]
- Resolves: bz#1250326
  (vfio device can't be hot unplugged on powerpc guest)
- Resolves: bz#1263039
  (SLOF doesn't allow enough room for CAS response with large maxmem)

* Thu Aug 06 2015 Miroslav Rezanina <mrezanin@redhat.com> - 20150313-3.gitc89b0df.el7
- slof-fbuffer-Improve-invert-region-helper.patch [bz#1237052]
- slof-fbuffer-Use-a-smaller-cursor.patch [bz#1237052]
- slof-terminal-Disable-the-terminal-write-trace-by-default.patch [bz#1237052]
- slof-fbuffer-Precalculate-line-length-in-bytes.patch [bz#1237052]
- slof-fbuffer-Implement-MRMOVE-as-an-accelerated-primitive.patch [bz#1237052]
- slof-fbuffer-Implement-RFILL-as-an-accelerated-primitive.patch [bz#1237052]
- slof-Add-missing-half-word-access-case-to-_FASTRMOVE-and-.patch [bz#1237052]
- Resolves: bz#1237052
  (Curser movement issue - the curser would move right and left before get its position in grub interface of a qemu-kvm guest)

* Tue Jun 09 2015 Miroslav Rezanina <mrezanin@redhat.com> - 20150313-2.gitc89b0df.el7
- slof-fbuffer-simplify-address-computations-in-fb8-toggle-.patch [bz#1212256]
- slof-fbuffer-introduce-the-invert-region-helper.patch [bz#1212256]
- slof-fbuffer-introduce-the-invert-region-x-helper.patch [bz#1212256]
- slof-spec-Remove-FlashingSLOF.pdf.patch [bz#1226264]
- Resolves: bz#1212256
  ([Power KVM] Grub interface of guest response slow)
- Resolves: bz#1226264
  (Remove FlashingSLOF.pdf)

* Thu May 28 2015 Miroslav Rezanina <mrezanin@redhat.com> - 20150313-1.gitc89b0df
- rebase to 20150313 version
- Resolves: bz#1225720
  (Update SLOF package to match current qemu-kvm-rhev package)

* Tue Jan 27 2015 Miroslav Rezanina <mrezanin@redhat.com> - 20140630-4.gitf284ab3
- slof-Downstream-only-Workaround-for-TPS-environment-oddit.patch [bz#1183927]
- Resolves: bz#1183927
  (TPS srpm rebuild test failure for SLOF)

* Fri Nov 14 2014 Miroslav Rezanina <mrezanin@redhat.com> - 20140630-3.gitf284ab3
- slof-net-snk-use-socket-descriptor-in-the-network-stack.patch [bz#1158217]
- slof-ipv4-Fix-send-packet-across-a-subnet.patch [bz#1158217]
- Resolves: bz#1158217
  (SLOF can not reach tftp server on different subnet)

* Thu Aug 28 2014 Miroslav Rezanina <mrezanin@redhat.com> - 20140630-2.gitf284ab3
- building as noarch

* Tue Jun 24 2014 Miroslav Rezanina <mrezanin@redhat.com> - 20140630-1.gitf284ab3
- Initial version
