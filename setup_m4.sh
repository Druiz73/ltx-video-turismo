#!/bin/bash

# 🚀 Script de Configuración para Mac M4 - LTX-Video Turismo
# Este script optimiza tu Mac M4 para ejecutar LTX-Video con máximo rendimiento

echo "🏖️  Configurando LTX-Video para Mac M4..."
echo "=========================================="

# Verificar que estamos en macOS
if [[ "$OSTYPE" != "darwin"* ]]; then
    echo "❌ Este script es solo para macOS"
    exit 1
fi

# Verificar versión de macOS
MACOS_VERSION=$(sw_vers -productVersion)
echo "📱 macOS versión: $MACOS_VERSION"

# Verificar chip M4
CHIP_INFO=$(sysctl -n machdep.cpu.brand_string 2>/dev/null || echo "No disponible")
echo "🔧 Chip detectado: $CHIP_INFO"

# Verificar memoria RAM
RAM_GB=$(($(sysctl -n hw.memsize) / 1024 / 1024 / 1024))
echo "💾 RAM disponible: ${RAM_GB}GB"

# Verificar Python
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    echo "🐍 Python: $PYTHON_VERSION"
else
    echo "❌ Python3 no encontrado. Instálalo primero."
    exit 1
fi

# Crear directorio de outputs si no existe
mkdir -p outputs

echo ""
echo "🔧 Configurando variables de entorno para MPS..."

# Configurar variables de entorno para optimizar MPS
export PYTORCH_MPS_HIGH_WATERMARK_RATIO=0.8
export PYTORCH_ENABLE_MPS_FALLBACK=1

# Agregar al .zshrc o .bash_profile
SHELL_CONFIG=""
if [[ -f "$HOME/.zshrc" ]]; then
    SHELL_CONFIG="$HOME/.zshrc"
elif [[ -f "$HOME/.bash_profile" ]]; then
    SHELL_CONFIG="$HOME/.bash_profile"
else
    SHELL_CONFIG="$HOME/.zshrc"
    touch "$SHELL_CONFIG"
fi

# Verificar si ya están configuradas
if ! grep -q "PYTORCH_MPS_HIGH_WATERMARK_RATIO" "$SHELL_CONFIG"; then
    echo "" >> "$SHELL_CONFIG"
    echo "# LTX-Video MPS optimizations" >> "$SHELL_CONFIG"
    echo "export PYTORCH_MPS_HIGH_WATERMARK_RATIO=0.8" >> "$SHELL_CONFIG"
    echo "export PYTORCH_ENABLE_MPS_FALLBACK=1" >> "$SHELL_CONFIG"
    echo "✅ Variables de entorno agregadas a $SHELL_CONFIG"
else
    echo "ℹ️  Variables de entorno ya configuradas"
fi

echo ""
echo "📦 Verificando dependencias..."

# Verificar si existe el entorno virtual
if [[ ! -d "env" ]]; then
    echo "🔧 Creando entorno virtual..."
    python3 -m venv env
fi

# Activar entorno virtual
source env/bin/activate

# Verificar PyTorch
if python -c "import torch; print(f'PyTorch: {torch.__version__}')" 2>/dev/null; then
    echo "✅ PyTorch instalado"
    
    # Verificar soporte MPS
    if python -c "import torch; print(f'MPS disponible: {torch.backends.mps.is_available()}')" 2>/dev/null; then
        echo "✅ Soporte MPS habilitado"
    else
        echo "⚠️  Soporte MPS no disponible"
    fi
else
    echo "❌ PyTorch no instalado"
fi

# Verificar LTX-Video
if python -c "import ltx_video; print('✅ LTX-Video disponible')" 2>/dev/null; then
    echo "✅ LTX-Video instalado"
else
    echo "❌ LTX-Video no instalado"
fi

echo ""
echo "🎯 Configuración completada!"
echo ""
echo "📋 Próximos pasos:"
echo "1. Ejecuta: source env/bin/activate"
echo "2. Prueba: python test_turismo_optimizado.py"
echo "3. Para máxima calidad: python test_turismo.py"
echo ""
echo "💡 Tips para Mac M4:"
echo "- Cierra otras aplicaciones antes de generar videos"
echo "- Usa resoluciones HD (1216x704) para mejor calidad"
echo "- El modelo 2B es más rápido, el 13B es de mejor calidad"
echo ""
echo "🚀 ¡Tu Mac M4 está listo para generar videos turísticos!"
