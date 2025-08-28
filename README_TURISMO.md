# 🏖️ Generador de Contenido Turístico con LTX-Video

Este proyecto utiliza la tecnología de IA LTX-Video para generar contenido visual atractivo para paquetes turísticos, promociones de destinos y marketing turístico.

## 🚀 Características Principales

- **Generación de videos en tiempo real** con IA
- **Templates predefinidos** para diferentes tipos de destinos turísticos
- **Prompts personalizables** para contenido específico
- **Múltiples resoluciones** (SD, HD, 4K)
- **Diferentes niveles de calidad** (rápido, calidad, ultra-rápido)
- **Generación de paquetes completos** para destinos turísticos

## 📋 Requisitos del Sistema

- **Python 3.10+** (probado con Python 3.13.3)
- **macOS** (con soporte MPS) o **Linux/Windows** (con CUDA)
- **8GB+ RAM** recomendado
- **Espacio en disco** para modelos y videos generados

## 🛠️ Instalación

### 1. Clonar el repositorio
```bash
git clone https://github.com/Lightricks/LTX-Video.git
cd LTX-Video
```

### 2. Crear entorno virtual
```bash
python3 -m venv env
source env/bin/activate  # En macOS/Linux
# env\Scripts\activate   # En Windows
```

### 3. Instalar dependencias
```bash
pip install --upgrade pip
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
pip install -e ".[inference]"
```

## 🎬 Uso Rápido

### Script Simple de Prueba
```bash
python test_turismo.py
```

### Generador Avanzado Interactivo
```bash
python generador_turismo.py
```

## 📚 Templates Disponibles

### 1. **Playa Tropical** 🏖️
- Aguas cristalinas, palmeras, olas
- Perfecto para destinos caribeños

### 2. **Montaña y Aventura** ⛰️
- Senderos, cascadas, vistas panorámicas
- Ideal para destinos de ecoturismo

### 3. **Ciudad Histórica** 🏛️
- Arquitectura colonial, plazas, cultura
- Perfecto para ciudades patrimonio

### 4. **Selva Amazónica** 🌿
- Vegetación densa, ríos, vida silvestre
- Ideal para aventuras en la naturaleza

### 5. **Isla Exótica** 🏝️
- Playas vírgenes, arrecifes, atardeceres
- Perfecto para destinos paradisíacos

## ⚙️ Configuraciones de Modelos

### **Rápido** (Recomendado para pruebas)
- Modelo: `ltxv-2b-0.9.8-distilled`
- Velocidad: ⚡⚡⚡
- Calidad: ⭐⭐⭐
- VRAM: Bajo

### **Calidad** (Para producción)
- Modelo: `ltxv-13b-0.9.8-distilled`
- Velocidad: ⚡⚡
- Calidad: ⭐⭐⭐⭐⭐
- VRAM: Medio

### **Ultra Rápido** (Para iteraciones)
- Modelo: `ltxv-2b-0.9.8-distilled-fp8`
- Velocidad: ⚡⚡⚡⚡
- Calidad: ⭐⭐⭐
- VRAM: Muy bajo

## 🎯 Casos de Uso Turísticos

### **1. Videos Promocionales**
- Generar clips cortos para redes sociales
- Crear teasers para campañas de marketing
- Producir contenido para sitios web

### **2. Paquetes Turísticos Completos**
- Vista general del destino
- Actividades y experiencias
- Gastronomía local
- Opciones de hospedaje

### **3. Contenido Personalizado**
- Prompts específicos para destinos únicos
- Adaptación a diferentes audiencias
- Integración con branding corporativo

## 📝 Guía de Prompts

### **Estructura Recomendada**
1. **Acción principal** en una oración
2. **Detalles específicos** de movimientos y gestos
3. **Apariencia** de personajes/objetos
4. **Fondo y ambiente**
5. **Ángulos de cámara**
6. **Iluminación y colores**
7. **Cambios o eventos** que ocurren

### **Ejemplo de Prompt Efectivo**
```
"Una hermosa playa tropical con aguas cristalinas azules, palmeras moviéndose suavemente con la brisa, olas rompiendo en la orilla, cielo despejado con nubes blancas, vista panorámica de la costa, perfecta para vacaciones"
```

### **Tips para Prompts Turísticos**
- **Sé específico** sobre el tipo de destino
- **Incluye elementos culturales** locales
- **Describe la experiencia** del viajero
- **Menciona actividades** disponibles
- **Enfatiza la belleza** natural o arquitectónica

## 🔧 Personalización Avanzada

### **Modificar Templates**
Edita el archivo `generador_turismo.py` para:
- Agregar nuevos templates
- Modificar prompts existentes
- Ajustar configuraciones de calidad
- Personalizar resoluciones

### **Integración con APIs**
El código puede ser fácilmente integrado con:
- Sistemas de reservas turísticas
- Plataformas de marketing
- Aplicaciones móviles
- Sitios web corporativos

## 📊 Rendimiento y Optimización

### **Tiempos de Generación Estimados**
- **Video HD (3s)**: 2-5 minutos (modelo rápido)
- **Video HD (5s)**: 3-8 minutos (modelo rápido)
- **Video 4K (3s)**: 5-15 minutos (modelo calidad)

### **Optimización de Recursos**
- Usa modelos distilled para iteraciones rápidas
- Genera en resolución SD para pruebas
- Mantén duraciones cortas para desarrollo
- Usa seeds fijos para reproducibilidad

## 🚨 Solución de Problemas

### **Error: "Model not found"**
- Verifica que los archivos de configuración estén presentes
- Descarga los modelos desde HuggingFace si es necesario

### **Error: "Out of memory"**
- Reduce la resolución del video
- Usa modelos más pequeños (2B en lugar de 13B)
- Cierra otras aplicaciones que consuman memoria

### **Error: "CUDA not available"**
- En macOS, usa modelos con soporte MPS
- En Windows/Linux, instala PyTorch con CUDA

## 🔮 Próximas Funcionalidades

- [ ] **Integración con APIs de turismo**
- [ ] **Generación automática de playlists**
- [ ] **Soporte para múltiples idiomas**
- [ ] **Templates para eventos especiales**
- [ ] **Exportación a formatos profesionales**

## 📞 Soporte y Comunidad

- **Documentación oficial**: [LTX-Video GitHub](https://github.com/Lightricks/LTX-Video)
- **Comunidad Discord**: [LTX-Video Discord](https://discord.gg/Mn8BRgUKKy)
- **Demo online**: [LTX-Studio](https://app.ltx.studio/)

## 📄 Licencia

Este proyecto utiliza LTX-Video bajo la licencia OpenRail-M, que permite uso comercial.

## 🙏 Agradecimientos

- **Lightricks** por desarrollar LTX-Video
- **Comunidad open source** por las contribuciones
- **Desarrolladores** que mantienen las dependencias

---

**¡Que tengas éxito con tu proyecto turístico! 🎉**

*Genera contenido atractivo, conecta con viajeros y haz crecer tu negocio turístico con la potencia de la IA.*
