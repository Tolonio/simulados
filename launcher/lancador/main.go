// Lançador leve: não embute nada. Abre a tela inicial (index.html) num navegador conhecido.
package main

import (
	"net/url"
	"os"
	"os/exec"
	"path/filepath"
	"strings"
	"syscall"
	"unsafe"
)

var (
	user32        = syscall.NewLazyDLL("user32.dll")
	shell32       = syscall.NewLazyDLL("shell32.dll")
	messageBoxW   = user32.NewProc("MessageBoxW")
	shellExecuteW = shell32.NewProc("ShellExecuteW")
)

func u16(s string) *uint16 { p, _ := syscall.UTF16PtrFromString(s); return p }

func msg(t string) {
	messageBoxW.Call(0, uintptr(unsafe.Pointer(u16(t))), uintptr(unsafe.Pointer(u16("Simulados UFOP"))), 0x40)
}

func exists(p string) bool { _, e := os.Stat(p); return e == nil }

func fileURL(p string) string {
	u := url.URL{Scheme: "file", Path: "/" + strings.ReplaceAll(p, `\`, "/")}
	return u.String()
}

func main() {
	exe, _ := os.Executable()
	dir := filepath.Dir(exe)
	local := os.Getenv("LOCALAPPDATA")
	candidates := []string{
		filepath.Join(dir, "Simulados UFOP", "index.html"),
		filepath.Join(dir, "index.html"),
		filepath.Join(local, "SimuladosUFOP", "index.html"),
	}
	index := ""
	for _, c := range candidates {
		if exists(c) {
			index = c
			break
		}
	}
	if index == "" {
		msg("Não encontrei a pasta \"Simulados UFOP\" ao lado deste programa.\nEla precisa ficar na mesma pasta do .exe.")
		return
	}
	link := fileURL(index)
	pf, pf86 := os.Getenv("ProgramFiles"), os.Getenv("ProgramFiles(x86)")
	browsers := []string{
		filepath.Join(pf, `Google\Chrome\Application\chrome.exe`),
		filepath.Join(pf86, `Google\Chrome\Application\chrome.exe`),
		filepath.Join(local, `Google\Chrome\Application\chrome.exe`),
		filepath.Join(pf86, `Microsoft\Edge\Application\msedge.exe`),
		filepath.Join(pf, `Microsoft\Edge\Application\msedge.exe`),
		filepath.Join(pf, `Mozilla Firefox\firefox.exe`),
		filepath.Join(local, `Programs\Opera\opera.exe`),
	}
	for _, b := range browsers {
		if exists(b) {
			if exec.Command(b, "--new-window", link).Start() == nil {
				return
			}
		}
	}
	r, _, _ := shellExecuteW.Call(0, uintptr(unsafe.Pointer(u16("open"))), uintptr(unsafe.Pointer(u16(index))), 0, 0, 1)
	if r <= 32 {
		msg("Não consegui abrir o navegador.\nAbra este arquivo com dois cliques:\n" + index)
	}
}
