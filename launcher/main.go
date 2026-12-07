package main

import (
	"embed"
	"io/fs"
	"os"
	"os/exec"
	"path/filepath"
	"strings"
	"syscall"
	"unsafe"
)

//go:embed web
var site embed.FS

var (
	shell32       = syscall.NewLazyDLL("shell32.dll")
	user32        = syscall.NewLazyDLL("user32.dll")
	shellExecuteW = shell32.NewProc("ShellExecuteW")
	messageBoxW   = user32.NewProc("MessageBoxW")
)

func u16(s string) *uint16 { p, _ := syscall.UTF16PtrFromString(s); return p }

func msg(text string) {
	messageBoxW.Call(0, uintptr(unsafe.Pointer(u16(text))), uintptr(unsafe.Pointer(u16("Simulados UFOP"))), 0x40)
}

// abre o arquivo com o programa padrão do Windows (navegador)
func open(path string) bool {
	r, _, _ := shellExecuteW.Call(0, uintptr(unsafe.Pointer(u16("open"))), uintptr(unsafe.Pointer(u16(path))), 0, 0, 1)
	if r > 32 {
		return true
	}
	cmd := exec.Command("explorer.exe", path)
	return cmd.Start() == nil
}

func extract(dir string, pdfs bool) {
	fs.WalkDir(site, "web", func(p string, d fs.DirEntry, err error) error {
		if err != nil {
			return nil
		}
		rel, _ := filepath.Rel("web", filepath.FromSlash(p))
		dst := filepath.Join(dir, rel)
		if d.IsDir() {
			os.MkdirAll(dst, 0o755)
			return nil
		}
		isPdf := strings.HasSuffix(strings.ToLower(p), ".pdf")
		if isPdf != pdfs {
			return nil
		}
		if isPdf {
			info, _ := d.Info()
			if st, e := os.Stat(dst); e == nil && st.Size() == info.Size() {
				return nil // PDF já extraído
			}
		}
		data, _ := site.ReadFile(p)
		os.WriteFile(dst, data, 0o644)
		return nil
	})
}

func main() {
	base, err := os.UserCacheDir() // %LOCALAPPDATA%
	if err != nil {
		base = os.TempDir()
	}
	dir := filepath.Join(base, "SimuladosUFOP")
	extract(dir, false) // páginas primeiro (rápido)
	index := filepath.Join(dir, "index.html")
	if !open(index) {
		msg("Não consegui abrir o navegador automaticamente.\n\nAbra este arquivo manualmente:\n" + index)
	}
	extract(dir, true) // depois os PDFs (pode levar alguns segundos na 1ª vez)
}
