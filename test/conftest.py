"""Configuração compartilhada do pytest.

Adiciona a raiz do projeto ao sys.path para que os imports
`from classes...`, `from interfaces...` e `from factory...` funcionem.
"""
import sys
from pathlib import Path

RAIZ_DO_PROJETO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ_DO_PROJETO))
