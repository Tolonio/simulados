package main

import (
	"embed"
	"os"
	"os/exec"
	"path/filepath"
	"syscall"
)

//go:embed web/*
var site embed.FS

func main() {
	base, err := os.UserCacheDir() // %LOCALAPPDATA% no Windows
	if err != nil {
		base = os.TempDir()
	}
	dir := filepath.Join(base, "SimuladosUFOP")
	os.MkdirAll(dir, 0o755)
	entries, _ := site.ReadDir("web")
	for _, e := range entries {
		data, _ := site.ReadFile("web/" + e.Name())
		os.WriteFile(filepath.Join(dir, e.Name()), data, 0o644)
	}
	cmd := exec.Command("rundll32", "url.dll,FileProtocolHandler", filepath.Join(dir, "index.html"))
	cmd.SysProcAttr = &syscall.SysProcAttr{HideWindow: true}
	cmd.Start()
}
