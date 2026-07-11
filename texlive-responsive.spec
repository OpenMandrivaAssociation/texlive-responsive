%global tl_name responsive
%global tl_revision 79240

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.1b
Release:	%{tl_revision}.1
Summary:	Responsive design methods for LaTeX
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/responsive
License:	lppl1.3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/responsive.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/responsive.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
Responsive design aims to display text and other design elements well on
variety of outputs, including electronic devices or various paper sizes.
It originated on the Web, using Cascading Style Sheets to change design
elements. This package tries to achieve similar results with LaTeX. The
main aim is to support the output of multiple editions of one document
with readable font sizes regardless of the physical size of the produced
PDF, from smartphones or e-ink readers to printed A4 pages.

