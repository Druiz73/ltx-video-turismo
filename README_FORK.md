# 🏖️ LTX-Video para Turismo - Fork Personalizado

Este es un fork personalizado del proyecto [LTX-Video](https://github.com/Lightricks/LTX-Video) optimizado específicamente para la generación de contenido turístico y promocional.

## 🎯 ¿Qué hace este fork?

- **Generación de videos turísticos** con IA en tiempo real
- **Templates predefinidos** para diferentes tipos de destinos
- **Scripts optimizados** para diferentes niveles de hardware
- **Configuraciones personalizadas** para proyectos turísticos
- **Integración fácil** con sistemas de marketing turístico

## 🚀 Características Principales

### ✨ **Scripts Incluidos**
- `test_turismo.py` - Prueba básica del sistema
- `test_turismo_optimizado.py` - Versión optimizada para memoria limitada
- `generador_turismo.py` - Generador avanzado con menú interactivo
- `README_TURISMO.md` - Documentación completa del proyecto

### 🎬 **Templates Turísticos**
- **Playa Tropical** 🏖️ - Destinos caribeños
- **Montaña y Aventura** ⛰️ - Ecoturismo
- **Ciudad Histórica** 🏛️ - Patrimonio cultural
- **Selva Amazónica** 🌿 - Naturaleza salvaje
- **Isla Exótica** 🏝️ - Destinos paradisíacos

### ⚙️ **Configuraciones de Modelos**
- **Rápido**: `ltxv-2b-0.9.8-distilled` (bajo VRAM)
- **Calidad**: `ltxv-13b-0.9.8-distilled` (alta calidad)
- **Ultra Rápido**: `ltxv-2b-0.9.8-distilled-fp8` (máxima velocidad)

## 🖥️ Requisitos del Sistema

### **Mínimos**
- Python 3.10+
- 8GB+ RAM
- macOS 12+ (MPS) / Linux/Windows (CUDA)

### **Recomendados para M4**
- Python 3.10+
- 16GB+ RAM
- macOS 14+ con chip M4
- Soporte completo para MPS

## 📥 Instalación en Mac M4

### 1. **Clonar tu fork**
```bash
git clone https://github.com/TU_USUARIO/ltx-video-turismo.git
cd ltx-video-turismo
```

### 2. **Crear entorno virtual**
```bash
python3 -m venv env
source env/bin/activate
```

### 3. **Instalar dependencias optimizadas para M4**
```bash
pip install --upgrade pip
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
pip install -e ".[inference]"
```

### 4. **Verificar instalación**
```bash
python -c "import ltx_video; print('✅ LTX-Video instalado correctamente!')"
```

## 🎬 Uso Rápido

### **Prueba Básica**
```bash
python test_turismo.py
```

### **Prueba Optimizada (recomendada para M4)**
```bash
python test_turismo_optimizado.py
```

### **Generador Avanzado**
```bash
python generador_turismo.py
```

## 🔧 Configuración para Mac M4

### **Optimizaciones Específicas**
- **Resolución HD**: 1216x704 (máxima calidad)
- **Frames**: 25-33 (1-1.1 segundos)
- **Modelo**: 2B distilled para velocidad, 13B para calidad
- **MPS**: Habilitado por defecto en macOS

### **Configuración de Memoria**
```bash
# En tu shell, antes de ejecutar:
export PYTORCH_MPS_HIGH_WATERMARK_RATIO=0.8
```

## 📊 Rendimiento Esperado en M4

### **Modelo 2B Distilled**
- **Video HD (3s)**: 1-3 minutos
- **Video HD (5s)**: 2-5 minutos
- **Resolución 4K**: 3-8 minutos

### **Modelo 13B Distilled**
- **Video HD (3s)**: 3-6 minutos
- **Video HD (5s)**: 5-10 minutos
- **Resolución 4K**: 8-15 minutos

## 🎯 Casos de Uso Turísticos

### **1. Marketing Digital**
- Videos para redes sociales
- Contenido para sitios web
- Campañas publicitarias

### **2. Paquetes Turísticos**
- Presentaciones de destinos
- Catálogos virtuales
- Material promocional

### **3. Contenido Personalizado**
- Videos para clientes específicos
- Adaptación a diferentes audiencias
- Integración con branding

## 🚨 Solución de Problemas

### **Error de Memoria MPS**
```bash
# Solución 1: Reducir resolución
height=640, width=352

# Solución 2: Reducir frames
num_frames=17

# Solución 3: Usar modelo más pequeño
pipeline_config="configs/ltxv-2b-0.9.8-distilled.yaml"
```

### **Modelo No Encontrado**
- Los modelos se descargan automáticamente desde HuggingFace
- Verifica tu conexión a internet
- Asegúrate de tener espacio en disco (10GB+)

## 🔮 Próximas Funcionalidades

- [ ] **Integración con APIs de turismo**
- [ ] **Generación automática de playlists**
- [ ] **Soporte para múltiples idiomas**
- [ ] **Templates para eventos especiales**
- [ ] **Exportación a formatos profesionales**

## 📞 Soporte

- **Issues**: [GitHub Issues](https://github.com/TU_USUARIO/ltx-video-turismo/issues)
- **Documentación original**: [LTX-Video](https://github.com/Lightricks/LTX-Video)
- **Comunidad**: [LTX-Video Discord](https://discord.gg/Mn8BRgUKKy)

## 📄 Licencia

Este fork mantiene la licencia original de LTX-Video (OpenRail-M) que permite uso comercial.

## 🙏 Agradecimientos

- **Lightricks** por desarrollar LTX-Video
- **Comunidad open source** por las contribuciones
- **Apple** por el chip M4 y soporte MPS

---

**¡Que tengas éxito con tu proyecto turístico! 🎉**

*Genera contenido atractivo, conecta con viajeros y haz crecer tu negocio turístico con la potencia de la IA en tu Mac M4.*
