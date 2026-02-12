import tkinter as tk
from tkinter import ttk, messagebox, font, scrolledtext
from datetime import datetime
import os
from PIL import Image, ImageTk, ImageDraw
import sys
import io

# Configurar la salida de consola para UTF-8 en Windows
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# ==================== CONFIGURACIÓN DE IMÁGENES ====================
BASE_IMAGE_PATH = "Imagenes"

if not os.path.exists(BASE_IMAGE_PATH):
    print(f"⚠️ Advertencia: La carpeta '{BASE_IMAGE_PATH}' no existe.")
    BASE_IMAGE_PATH = None

# ==================== DATOS DEL PRODUCTO ====================
PRODUCTOS = [
    {"nombre": "Hamburguesa Doble", "precio": 18000, "categoria": "comida", 
     "descripcion": "Doble carne, queso, lechuga, tomate", "color": "#FF6B6B", 
     "emoji": "🍔", "imagen": "hamburguesa.png"},
    {"nombre": "Pizza Personal", "precio": 15000, "categoria": "comida",
     "descripcion": "Pepperoni, champiñones, extra queso", "color": "#FFA726", 
     "emoji": "🍕", "imagen": "pizza.png"},
    {"nombre": "Hot Dog Especial", "precio": 12000, "categoria": "comida",
     "descripcion": "Salchicha premium con toppings especiales", "color": "#FF7043", 
     "emoji": "🌭", "imagen": "hotdog.png"},
    {"nombre": "Tacos x3", "precio": 14000, "categoria": "comida",
     "descripcion": "Tres tacos de res con salsa especial", "color": "#66BB6A", 
     "emoji": "🌮", "imagen": "tacos.png"},
    {"nombre": "Papas Fritas Grandes", "precio": 8000, "categoria": "comida",
     "descripcion": "Porción grande con salsa a elección", "color": "#FFCA28", 
     "emoji": "🍟", "imagen": "papas.png"},
    {"nombre": "Alitas de Pollo", "precio": 16000, "categoria": "comida",
     "descripcion": "10 piezas con salsa BBQ o Buffalo", "color": "#EF5350", 
     "emoji": "🍗", "imagen": "alitas.png"},
    {"nombre": "Coca-Cola 500ml", "precio": 3000, "categoria": "bebida",
     "descripcion": "Refresco de cola tamaño mediano", "color": "#C62828", 
     "emoji": "🥤", "imagen": "cocacola.png"},
    {"nombre": "Jugo Natural", "precio": 3500, "categoria": "bebida",
     "descripcion": "Jugo de naranja o frutas tropicales", "color": "#FF9800", 
     "emoji": "🧃", "imagen": "jugos.png"},
    {"nombre": "Agua Mineral", "precio": 2000, "categoria": "bebida",
     "descripcion": "Agua purificada 600ml", "color": "#29B6F6", 
     "emoji": "💧", "imagen": "agua.png"},
    {"nombre": "Té Helado", "precio": 2500, "categoria": "bebida",
     "descripcion": "Té verde o negro con limón", "color": "#43A047", 
     "emoji": "🍵", "imagen": "te.png"},
    {"nombre": "Helado de Vainilla", "precio": 5000, "categoria": "postre",
     "descripcion": "Helado artesanal con toppings", "color": "#FFF176", 
     "emoji": "🍦", "imagen": "helado.png"},
    {"nombre": "Brownie con Helado", "precio": 7000, "categoria": "postre",
     "descripcion": "Brownie caliente con helado de vainilla", "color": "#8D6E63", 
     "emoji": "🧁", "imagen": "brownihelado.png"},
    {"nombre": "Torta de Chocolate", "precio": 6000, "categoria": "postre",
     "descripcion": "Porción de torta triple chocolate", "color": "#5D4037", 
     "emoji": "🍰", "imagen": "tortachoc.png"},
    {"nombre": "Flan de Caramelo", "precio": 4500, "categoria": "postre",
     "descripcion": "Flan casero con caramelo", "color": "#FFCC80", 
     "emoji": "🍮", "imagen": "flan.png"}
]

ZONAS = {
    "Zona A - $5,000": 5000,
    "Zona B - $8,000": 8000,
    "Zona C - $12,000": 12000
}

METODOS_PAGO = [
    ("Efectivo", "💰 Efectivo"),
    ("Crédito", "💳 Crédito"),
    ("Débito", "💳 Débito"),
    ("Transferencia", "📱 Transferencia")
]

class DomiFlashApp:

    def get_pastel_color(self, hex_color):
        """Convertir un color hexadecimal a una versión pastel más clara"""
        # Simplemente usa un color pastel predefinido basado en la categoría
        pastel_colors = {
            "#FF9F43": "#FFE0B2",  # Naranja pastel
            "#74B9FF": "#E3F2FD",  # Azul pastel
            "#A29BFE": "#F3E5F5"   # Púrpura pastel
        }
        return pastel_colors.get(hex_color, "#F5F5F5")  # Gris pastel por defecto


    def __init__(self, root):
        self.root = root
        self.root.title("🚀 DomiFlash - Fast Food Delivery")
        
        # Obtener dimensiones de pantalla
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        
        # Usar tamaño más grande para mejor visualización
        window_width = min(1350, screen_width - 50)
        window_height = min(850, screen_height - 50)
        
        # Centrar ventana
        center_x = int(screen_width/2 - window_width/2)
        center_y = int(screen_height/2 - window_height/2)
        
        self.root.geometry(f'{window_width}x{window_height}+{center_x}+{center_y}')
        self.root.minsize(1200, 700)
        
        # Permitir redimensionamiento
        self.root.resizable(True, True)
        
        # Diccionario para almacenar imágenes cargadas
        self.imagenes_cargadas = {}
        
        # Cargar logo si existe
        self.logo_img = None
        if BASE_IMAGE_PATH and os.path.exists(os.path.join(BASE_IMAGE_PATH, "logo.png")):
            try:
                logo_path = os.path.join(BASE_IMAGE_PATH, "logo.png")
                original_logo = Image.open(logo_path)
                original_logo = original_logo.resize((50, 50), Image.Resampling.LANCZOS)
                self.logo_img = ImageTk.PhotoImage(original_logo)
            except Exception as e:
                print(f"⚠️ Error cargando logo: {e}")
                self.logo_img = None
        
        # ==================== NUEVA PALETA DE COLORES PASTEL ====================
        # Inspirada en Rappi/Didi - colores suaves y modernos
        self.colors = {
            # Fondo principal pastel
            "background": "#F8F9FA",
            "surface": "#FFFFFF",
            "surface_light": "#F1F3F4",
            
            # Colores de acento (más suaves)
            "primary": "#FF6B35",      # Naranja Rappi
            "primary_light": "#FFE0D6", # Naranja pastel
            "secondary": "#6C63FF",     # Púrpura moderno
            "accent": "#00B894",        # Verde éxito
            
            # Estados
            "success": "#00B894",       # Verde
            "warning": "#FF9F43",       # Naranja
            "danger": "#FF6B6B",        # Rojo suave
            
            # Textos
            "text_primary": "#2D3436",   # Negro suave
            "text_secondary": "#636E72", # Gris
            "text_light": "#FFFFFF",
            
            # Bordes y sombras
            "border": "#DFE6E9",
            "shadow": "rgba(0,0,0,0.1)",
            
            # Categorías con colores pastel
            "comida": "#FF9F43",     # Naranja pastel
            "bebida": "#74B9FF",     # Azul pastel
            "postre": "#A29BFE"      # Púrpura pastel
        }
        
        self.root.configure(bg=self.colors["background"])
        
        # Variables de estado
        self.carrito = []
        self.subtotal_var = tk.StringVar(value="$0")
        self.descuentos_var = tk.StringVar(value="$0")
        self.domicilio_var = tk.StringVar(value="$0")
        self.total_var = tk.StringVar(value="$0")
        self.promos_aplicadas = []
        
        # Variables para controles de cantidad
        self.cantidades_vars = {}
        
        # Variables de configuración
        self.zona_var = tk.StringVar(value="Zona A - $5,000")
        self.pago_var = tk.StringVar(value="Efectivo")
        self.cupon_var = tk.StringVar()
        self.hora_var = tk.StringVar()
        
        # Configurar horas disponibles (de 10:00 a 22:00)
        self.horas_disponibles = [f"{h:02d}:00" for h in range(10, 23)]
        self.hora_var.set("19:00")
        
        # Configurar estilos personalizados
        self.setup_styles()
        
        # Crear interfaz principal
        self.setup_ui()
        
    def setup_styles(self):
        """Configurar estilos personalizados con tipografía moderna"""
        # Fuentes modernas y llamativas
        self.title_font = ("Segoe UI", 26, "bold")
        self.subtitle_font = ("Segoe UI", 16, "bold")
        self.card_title_font = ("Segoe UI", 14, "bold")
        self.body_font = ("Segoe UI", 11)
        self.small_font = ("Segoe UI", 10)
        self.button_font = ("Segoe UI", 11, "bold")
        self.price_font = ("Segoe UI", 15, "bold")
        
    def load_image(self, image_name, size):
        """Cargar imagen y ajustarla para ocupar todo el contenedor"""
        if not BASE_IMAGE_PATH:
            return None

        try:
            image_path = os.path.join(BASE_IMAGE_PATH, image_name)
            if not os.path.exists(image_path):
                return None

            key = f"{image_name}_{size[0]}_{size[1]}"
            if key in self.imagenes_cargadas:
                return self.imagenes_cargadas[key]

            img = Image.open(image_path)

            # Redimensionar para llenar TODO el contenedor
            img = img.resize(size, Image.Resampling.LANCZOS)

            photo = ImageTk.PhotoImage(img)
            self.imagenes_cargadas[key] = photo
            return photo

        except Exception as e:
            print(f"⚠️ Error cargando imagen {image_name}: {e}")
            return None

    
    def create_rounded_rectangle(self, canvas, x1, y1, x2, y2, radius=25, **kwargs):
        """Crear un rectángulo con esquinas redondeadas en un canvas"""
        points = [
            x1 + radius, y1,
            x2 - radius, y1,
            x2, y1,
            x2, y1 + radius,
            x2, y2 - radius,
            x2, y2,
            x2 - radius, y2,
            x1 + radius, y2,
            x1, y2,
            x1, y2 - radius,
            x1, y1 + radius,
            x1, y1
        ]
        
        return canvas.create_polygon(points, smooth=True, **kwargs)
        
    def setup_ui(self):
        """Configurar la interfaz de usuario principal estilo Rappi"""
        # Configurar grid principal
        self.root.grid_columnconfigure(0, weight=4)
        self.root.grid_columnconfigure(1, weight=1)
        self.root.grid_rowconfigure(0, weight=0)
        self.root.grid_rowconfigure(1, weight=1)
        
        # ==================== HEADER SUPERIOR ====================
        header = tk.Frame(self.root, bg=self.colors["primary"], height=64)
        header.grid(row=0, column=0, columnspan=2, sticky="ew", padx=0, pady=0)
        header.grid_propagate(False)
        
        # Contenido del header
        header_content = tk.Frame(header, bg=self.colors["primary"])
        header_content.pack(fill="both", expand=True, padx=20, pady=6)
        
        # Logo y nombre a la izquierda
        logo_frame = tk.Frame(header_content, bg=self.colors["primary"])
        logo_frame.pack(side="left", fill="y")
        
        if self.logo_img:
            logo_label = tk.Label(logo_frame, image=self.logo_img, 
                                 bg=self.colors["primary"])
            logo_label.pack(side="left", padx=(0, 15))
        else:
            logo_text = tk.Label(logo_frame, text="🚀", font=("Segoe UI", 28), 
                               bg=self.colors["primary"], fg="white")
            logo_text.pack(side="left", padx=(0, 15))
        
        # Título
        title_frame = tk.Frame(logo_frame, bg=self.colors["primary"])
        title_frame.pack(side="left", fill="y")
        
        tk.Label(title_frame, text="DOMIFLASH", font=self.title_font,
                bg=self.colors["primary"], fg="white").pack(anchor="w")
        
        tk.Label(title_frame, text="Delivery Express • 10:00 - 22:00",
                font=self.small_font, bg=self.colors["primary"], 
                fg="white").pack(anchor="w")
        
        # Hora actual a la derecha
        time_frame = tk.Frame(header_content, bg=self.colors["primary"])
        time_frame.pack(side="right", fill="y")
        
        current_time = datetime.now().strftime("%I:%M %p")
        tk.Label(time_frame, text=f"🕒 {current_time}", 
                font=("Segoe UI", 12, "bold"), 
                bg=self.colors["primary"], 
                fg="white").pack()
        
        # ==================== PANEL IZQUIERDO - MENÚ ====================
        left_panel = tk.Frame(self.root, bg=self.colors["background"], padx=20, pady=20)
        left_panel.grid(row=1, column=0, sticky="nsew", padx=(20, 10), pady=20)
        
        # Título del menú
        menu_header = tk.Frame(left_panel, bg=self.colors["background"])
        menu_header.pack(fill="x", pady=(0, 20))
        
        tk.Label(menu_header, text="🍔 MENÚ POPULAR", font=self.subtitle_font,
                bg=self.colors["background"], fg=self.colors["text_primary"]).pack(side="left")
        
        count_label = tk.Label(menu_header, text=f"{len(PRODUCTOS)} productos disponibles",
                              font=self.small_font, bg=self.colors["background"],
                              fg=self.colors["text_secondary"])
        count_label.pack(side="right")
        
        # Contenedor scrollable para productos
        menu_container = tk.Frame(left_panel, bg=self.colors["background"])
        menu_container.pack(fill="both", expand=True)
        
        # Canvas con scrollbar visible y grande
        self.menu_canvas = tk.Canvas(menu_container, bg=self.colors["background"], 
                                    highlightthickness=0)
        
        # Scrollbar grande y visible
        menu_scrollbar = ttk.Scrollbar(menu_container, orient="vertical",
                                      command=self.menu_canvas.yview)
        menu_scrollbar.pack(side="right", fill="y")
        
        self.menu_frame = tk.Frame(self.menu_canvas, bg=self.colors["background"])
        
        self.menu_frame.bind(
            "<Configure>",
            lambda e: self.menu_canvas.configure(scrollregion=self.menu_canvas.bbox("all"))
        )
        
        self.menu_canvas.create_window((0, 0), window=self.menu_frame, anchor="nw")
        self.menu_canvas.configure(yscrollcommand=menu_scrollbar.set)
        
        self.menu_canvas.pack(side="left", fill="both", expand=True)
        
        # Crear tarjetas de productos
        self.create_product_cards()
        
        # ==================== PANEL DERECHO - CARRITO Y CONFIGURACIÓN ====================
        right_panel = tk.Frame(self.root, bg=self.colors["background"], padx=20, pady=20)
        right_panel.grid(row=1, column=1, sticky="nsew", padx=(10, 20), pady=20)
        
        # Contenedor scrollable para toda la columna derecha
        right_canvas = tk.Canvas(right_panel, bg=self.colors["background"], 
                                highlightthickness=0)
        right_scrollbar = ttk.Scrollbar(right_panel, orient="vertical",
                                       command=right_canvas.yview)
        right_scrollbar.pack(side="right", fill="y")
        
        self.right_content = tk.Frame(right_canvas, bg=self.colors["background"])
        
        self.right_content.bind(
            "<Configure>",
            lambda e: right_canvas.configure(scrollregion=right_canvas.bbox("all"))
        )
        
        right_canvas.create_window((0, 0), window=self.right_content, anchor="nw")
        right_canvas.configure(yscrollcommand=right_scrollbar.set)
        
        right_canvas.pack(side="left", fill="both", expand=True)
        
        # ========== SECCIÓN CARRITO ==========
        cart_section = tk.Frame(self.right_content, bg=self.colors["surface"],
                               padx=20, pady=20)
        cart_section.pack(fill="x", pady=(0, 20))
        
        # Título del carrito
        cart_header = tk.Frame(cart_section, bg=self.colors["surface"])
        cart_header.pack(fill="x", pady=(0, 15))
        
        tk.Label(cart_header, text="🛒 TU PEDIDO", font=self.subtitle_font,
                bg=self.colors["surface"], fg=self.colors["text_primary"]).pack(side="left")
        
        self.cart_count_label = tk.Label(cart_header, text="0 items",
                                        font=self.small_font,
                                        bg=self.colors["surface"],
                                        fg=self.colors["primary"])
        self.cart_count_label.pack(side="right")
        
        # Lista de productos en carrito
        self.cart_items_frame = tk.Frame(cart_section, bg=self.colors["surface"])
        self.cart_items_frame.pack(fill="x", pady=(0, 15))
        
        # Botones del carrito
        cart_buttons = tk.Frame(cart_section, bg=self.colors["surface"])
        cart_buttons.pack(fill="x", pady=(10, 0))
        
        # Botón vaciar con estilo redondeado
        vaciar_btn = tk.Button(cart_buttons, text="🗑️ Vaciar Carrito",
                              bg=self.colors["surface_light"],
                              fg=self.colors["danger"],
                              font=self.button_font,
                              relief="flat",
                              padx=20, pady=10,
                              command=self.vaciar_carrito,
                              bd=0)
        vaciar_btn.pack(side="left", padx=(0, 10))
        
        # Botón ver detalles con estilo redondeado
        detalles_btn = tk.Button(cart_buttons, text="📋 Ver Detalles",
                                bg=self.colors["primary_light"],
                                fg=self.colors["primary"],
                                font=self.button_font,
                                relief="flat",
                                padx=20, pady=10,
                                command=self.mostrar_detalles_carrito,
                                bd=0)
        detalles_btn.pack(side="left")
        
        # ========== SECCIÓN CONFIGURACIÓN ==========
        config_section = tk.Frame(self.right_content, bg=self.colors["surface"],
                                 padx=20, pady=20)
        config_section.pack(fill="x", pady=(0, 20))
        
        tk.Label(config_section, text="⚙️ CONFIGURAR ENTREGA", font=self.subtitle_font,
                bg=self.colors["surface"], fg=self.colors["text_primary"]).pack(anchor="w", pady=(0, 15))
        
        self.create_config_widgets(config_section)
        
        # ========== SECCIÓN PROMOCIONES ==========
        promo_section = tk.Frame(self.right_content, bg=self.colors["surface"],
                                padx=20, pady=20)
        promo_section.pack(fill="x", pady=(0, 20))
        
        tk.Label(promo_section, text="🎁 PROMOCIONES ACTIVAS", font=self.subtitle_font,
                bg=self.colors["surface"], fg=self.colors["text_primary"]).pack(anchor="w", pady=(0, 15))
        
        self.create_promo_widgets(promo_section)
        
        # ========== SECCIÓN TOTALES ==========
        total_section = tk.Frame(self.right_content, bg=self.colors["surface"],
                                padx=20, pady=20)
        total_section.pack(fill="x", pady=(0, 20))
        
        tk.Label(total_section, text="💰 TOTAL A PAGAR", font=self.subtitle_font,
                bg=self.colors["surface"], fg=self.colors["text_primary"]).pack(anchor="w", pady=(0, 15))
        
        self.create_total_widgets(total_section)
        
        # ========== BOTONES DE ACCIÓN ==========
        action_section = tk.Frame(self.right_content, bg=self.colors["background"])
        action_section.pack(fill="x", pady=(0, 20))
        
        # Botón recalcular
        recalcular_btn = tk.Button(action_section, text="🔄 CALCULAR TOTAL",
                                 bg=self.colors["surface"],
                                 fg=self.colors["text_primary"],
                                 font=self.button_font,
                                 relief="flat",
                                 padx=30, pady=15,
                                 command=self.calcular_total,
                                 bd=0)
        recalcular_btn.pack(fill="x", pady=(0, 10))
        
        # Botón finalizar (grande y prominente)
        finalizar_btn = tk.Button(action_section, text="✅ FINALIZAR PEDIDO",
                                bg=self.colors["primary"],
                                fg="white",
                                font=self.button_font,
                                relief="flat",
                                padx=30, pady=18,
                                command=self.finalizar_compra,
                                bd=0)
        finalizar_btn.pack(fill="x")
        
    def create_product_cards(self):
        """Crear tarjetas de productos con diseño estilo Rappi"""
        # Organizar en grid responsivo
        for i in range(0, len(PRODUCTOS), 2):
            row_frame = tk.Frame(self.menu_frame, bg=self.colors["background"])
            row_frame.pack(fill="x", pady=10)
            
            # Producto izquierdo
            if i < len(PRODUCTOS):
                self.create_product_card(row_frame, PRODUCTOS[i], "left")
            
            # Producto derecho
            if i + 1 < len(PRODUCTOS):
                self.create_product_card(row_frame, PRODUCTOS[i + 1], "right")
    
    def create_product_card(self, parent, producto, side):
        """Crear tarjeta de producto individual con esquinas redondeadas"""
        # Frame principal de la tarjeta
        card = tk.Frame(parent, bg=self.colors["background"],
                       padx=0, pady=0)
        
        if side == "left":
            card.pack(side="left", fill="both", expand=True, padx=(0, 10))
        else:
            card.pack(side="right", fill="both", expand=True, padx=(10, 0))
        
        # Contenedor interno con bordes redondeados (simulado con frame y borde)
        inner_card = tk.Frame(card, bg=self.colors["surface"],
                             relief="flat", bd=0)
        inner_card.pack(fill="both", expand=True, padx=0, pady=0)
        
        # Imagen del producto con bordes redondeados
        image_frame = tk.Frame(inner_card, bg=self.colors["surface_light"], 
                              height=140)
        image_frame.pack_propagate(False)
        image_frame.pack(fill="x", pady=(0, 15))
        
        img = self.load_image(producto["imagen"], (350, 180))
        if img:
            img_label = tk.Label(image_frame, image=img, bg=self.colors["surface_light"])
            img_label.pack(fill="both", expand=True)
        else:
            # Si no hay imagen, mostrar emoji grande
            emoji_frame = tk.Frame(image_frame, bg=producto["color"],  # Color con transparencia
                                  height=140)
            emoji_frame.pack_propagate(False)
            emoji_frame.pack(fill="both", expand=True)
            
            tk.Label(emoji_frame, text=producto["emoji"], 
                    font=("Segoe UI", 48),
                    bg=producto["color"],
                    fg=producto["color"]).pack(expand=True)
        
        # Contenido de la tarjeta
        content_frame = tk.Frame(inner_card, bg=self.colors["surface"], padx=15)
        content_frame.pack(fill="both", expand=True, pady=(0, 15))
        
        # Nombre y categoría
        name_frame = tk.Frame(content_frame, bg=self.colors["surface"])
        name_frame.pack(fill="x", pady=(0, 8))
        
        # Badge de categoría
        cat_bg = self.get_pastel_color(self.colors[producto["categoria"]])
        cat_frame = tk.Frame(name_frame, bg=cat_bg, padx=8, pady=3)
        cat_frame.pack(side="right")
        tk.Label(cat_frame, text=producto["categoria"].upper(),
                font=("Segoe UI", 8, "bold"),
                bg=cat_bg,
                fg=self.colors[producto["categoria"]]).pack()
        
        # Nombre del producto
        tk.Label(name_frame, text=producto["nombre"], 
                font=self.card_title_font,
                bg=self.colors["surface"], 
                fg=self.colors["text_primary"],
                anchor="w").pack(side="left", fill="x", expand=True)
        
        # Descripción
        tk.Label(content_frame, text=producto["descripcion"], 
                font=self.small_font,
                bg=self.colors["surface"], 
                fg=self.colors["text_secondary"],
                anchor="w", justify="left",
                wraplength=250).pack(anchor="w", pady=(0, 15))
        
        # Fila inferior: Precio y controles
        bottom_frame = tk.Frame(content_frame, bg=self.colors["surface"])
        bottom_frame.pack(fill="x")
        
        # Precio
        price_frame = tk.Frame(bottom_frame, bg=self.colors["surface"])
        price_frame.pack(side="left", fill="y")
        
        tk.Label(price_frame, text=f"${producto['precio']:,}", 
                font=self.price_font,
                bg=self.colors["surface"], 
                fg=self.colors["primary"]).pack(anchor="w")
        
        # Controles de cantidad
        controls_frame = tk.Frame(bottom_frame, bg=self.colors["surface"])
        controls_frame.pack(side="right")
        
        # Cantidad
        qty_var = tk.StringVar(value="1")
        self.cantidades_vars[producto["nombre"]] = qty_var
        
        # Frame para controles de cantidad estilo Rappi
        qty_control = tk.Frame(controls_frame, bg=self.colors["surface_light"],
                              relief="flat", bd=0)
        qty_control.pack(side="left", padx=(0, 10))
        
        # Botón menos
        minus_btn = tk.Button(qty_control, text="−", 
                            bg=self.colors["surface_light"],
                            fg=self.colors["text_primary"],
                            font=("Segoe UI", 14),
                            relief="flat", bd=0,
                            width=3,
                            command=lambda v=qty_var: self.decrement_qty(v))
        minus_btn.pack(side="left")
        
        # Display de cantidad
        qty_display = tk.Label(qty_control, textvariable=qty_var,
                              bg="white", 
                              fg=self.colors["text_primary"],
                              font=("Segoe UI", 11, "bold"),
                              width=3, relief="flat")
        qty_display.pack(side="left", padx=2)
        
        # Botón más
        plus_btn = tk.Button(qty_control, text="+",
                           bg=self.colors["surface_light"],
                           fg=self.colors["text_primary"],
                           font=("Segoe UI", 14),
                           relief="flat", bd=0,
                           width=3,
                           command=lambda v=qty_var: self.increment_qty(v))
        plus_btn.pack(side="left")
        
        # Botón Agregar con esquinas redondeadas
        add_btn = tk.Button(controls_frame, text="AGREGAR",
                          bg=self.colors["primary"],
                          fg="white",
                          font=self.button_font,
                          relief="flat", bd=0,
                          padx=20, pady=10,
                          command=lambda p=producto, v=qty_var: self.agregar_item(p, v))
        add_btn.pack(side="left")
    
    def decrement_qty(self, qty_var):
        """Decrementar cantidad"""
        try:
            current = int(qty_var.get())
            if current > 1:
                qty_var.set(str(current - 1))
        except ValueError:
            qty_var.set("1")
    
    def increment_qty(self, qty_var):
        """Incrementar cantidad"""
        try:
            current = int(qty_var.get())
            if current < 20:
                qty_var.set(str(current + 1))
        except ValueError:
            qty_var.set("1")
    
    def create_config_widgets(self, parent):
        """Crear widgets de configuración con diseño mejorado"""
        config_container = tk.Frame(parent, bg=self.colors["surface"])
        config_container.pack(fill="x")
        
        # ===== CUPÓN =====
        cupon_frame = tk.Frame(config_container, bg=self.colors["surface"], pady=10)
        cupon_frame.pack(fill="x", pady=5)
        
        tk.Label(cupon_frame, text="🎫 Cupón de descuento:", 
                font=self.body_font,
                bg=self.colors["surface"],
                fg=self.colors["text_primary"]).pack(anchor="w", pady=(0, 8))
        
        # Entry con estilo moderno
        cupon_entry = tk.Entry(cupon_frame,
                              textvariable=self.cupon_var,
                              font=self.body_font,
                              bg="white",
                              fg=self.colors["text_primary"],
                              relief="flat", bd=1,
                              width=30)
        cupon_entry.pack(fill="x", pady=(0, 5))
        
        # ===== HORA =====
        hora_frame = tk.Frame(config_container, bg=self.colors["surface"], pady=10)
        hora_frame.pack(fill="x", pady=5)
        
        tk.Label(hora_frame, text="🕐 Hora de entrega:", 
                font=self.body_font,
                bg=self.colors["surface"],
                fg=self.colors["text_primary"]).pack(anchor="w", pady=(0, 8))
        
        # Combobox con estilo moderno
        hora_combo = ttk.Combobox(hora_frame, 
                                 textvariable=self.hora_var,
                                 values=self.horas_disponibles,
                                 font=self.body_font, 
                                 state="readonly",
                                 width=28)
        hora_combo.pack(fill="x", pady=(0, 5))
        
        # ===== ZONA =====
        zona_frame = tk.Frame(config_container, bg=self.colors["surface"], pady=10)
        zona_frame.pack(fill="x", pady=5)
        
        tk.Label(zona_frame, text="📍 Zona de entrega:", 
                font=self.body_font,
                bg=self.colors["surface"],
                fg=self.colors["text_primary"]).pack(anchor="w", pady=(0, 8))
        
        # Frame para los RadioButtons de zona
        zonas_options = tk.Frame(zona_frame, bg=self.colors["surface"])
        zonas_options.pack(fill="x", pady=(0, 5))
        
        for zona in ZONAS:
            # Crear un frame para cada opción con estilo de card
            option_frame = tk.Frame(zonas_options, bg=self.colors["surface_light"],
                                   relief="flat", bd=0, padx=10, pady=8)
            option_frame.pack(fill="x", pady=3)
            
            rb = tk.Radiobutton(option_frame, text=zona, 
                               variable=self.zona_var,
                               value=zona,
                               bg=self.colors["surface_light"],
                               fg=self.colors["text_primary"],
                               font=self.body_font,
                               selectcolor=self.colors["primary"],
                               activebackground=self.colors["surface_light"],
                               activeforeground=self.colors["text_primary"],
                               anchor="w")
            rb.pack(side="left")
        
        # ===== MÉTODO DE PAGO =====
        pago_frame = tk.Frame(config_container, bg=self.colors["surface"], pady=10)
        pago_frame.pack(fill="x", pady=5)
        
        tk.Label(pago_frame, text="💳 Método de pago:", 
                font=self.body_font,
                bg=self.colors["surface"],
                fg=self.colors["text_primary"]).pack(anchor="w", pady=(0, 8))
        
        # Frame para los RadioButtons de pago (en grid 2x2)
        pago_options = tk.Frame(pago_frame, bg=self.colors["surface"])
        pago_options.pack(fill="x", pady=(0, 5))
        
        # Crear grid 2x2
        for i, (valor, texto_con_emoji) in enumerate(METODOS_PAGO):
            row = i // 2
            col = i % 2
            
            # Frame para cada opción de pago
            option_frame = tk.Frame(pago_options, bg=self.colors["surface_light"],
                                   relief="flat", bd=0, padx=15, pady=10)
            option_frame.grid(row=row, column=col, sticky="nsew", padx=5, pady=5)
            
            pago_options.grid_columnconfigure(col, weight=1)
            
            rb = tk.Radiobutton(option_frame, text=texto_con_emoji, 
                               variable=self.pago_var,
                               value=valor,
                               bg=self.colors["surface_light"],
                               fg=self.colors["text_primary"],
                               font=self.body_font,
                               selectcolor=self.colors["primary"],
                               activebackground=self.colors["surface_light"],
                               activeforeground=self.colors["text_primary"])
            rb.pack(expand=True)
    
    def create_promo_widgets(self, parent):
        """Crear widgets de promociones estilo Rappi"""
        promos = [
            ("🍔🥤", "COMBO BEBIDA", "2+ comidas + 1 bebida = 10% descuento"),
            ("🍰", "POSTRE GRATIS", "Compra ≥ $60,000 con postre = postre gratis"),
            ("🎫", "CUPÓN DOMI20", "20% descuento (18-21h + tarjeta)"),
            ("🚚", "ENVÍO GRATIS", "Compra ≥ $80,000 = domicilio gratis")
        ]
        
        for emoji, titulo, desc in promos:
            # Card de promoción
            promo_card = tk.Frame(parent, bg="#dff9ec",
                                 relief="flat", bd=0,
                                 padx=15, pady=12)
            promo_card.pack(fill="x", pady=6)
            
            # Emoji grande
            emoji_label = tk.Label(promo_card, text=emoji,
                                  font=("Segoe UI", 20),
                                  bg="#dff9ec",
                                  fg=self.colors["text_primary"])
            emoji_label.pack(side="left", padx=(0, 15))
            
            # Contenido
            content_frame = tk.Frame(promo_card, bg="#dff9ec")
            content_frame.pack(side="left", fill="both", expand=True)
            
            tk.Label(content_frame, text=titulo,
                    font=("Segoe UI", 11, "bold"),
                    bg="#dff9ec",
                    fg=self.colors["text_primary"]).pack(anchor="w")
            
            tk.Label(content_frame, text=desc,
                    font=("Segoe UI", 9),
                    bg="#dff9ec",
                    fg=self.colors["text_secondary"]).pack(anchor="w")
    
    def create_total_widgets(self, parent):
        """Crear widgets de totales con diseño limpio"""
        total_container = tk.Frame(parent, bg=self.colors["surface"])
        total_container.pack(fill="x")
        
        # Subtotal
        subtotal_frame = tk.Frame(total_container, bg=self.colors["surface"], pady=8)
        subtotal_frame.pack(fill="x")
        
        tk.Label(subtotal_frame, text="Subtotal:", 
                font=self.body_font,
                bg=self.colors["surface"],
                fg=self.colors["text_secondary"]).pack(side="left")
        
        tk.Label(subtotal_frame, textvariable=self.subtotal_var,
                font=self.body_font,
                bg=self.colors["surface"],
                fg=self.colors["text_primary"]).pack(side="right")
        
        # Descuentos
        descuentos_frame = tk.Frame(total_container, bg=self.colors["surface"], pady=8)
        descuentos_frame.pack(fill="x")
        
        tk.Label(descuentos_frame, text="Descuentos:", 
                font=self.body_font,
                bg=self.colors["surface"],
                fg=self.colors["text_secondary"]).pack(side="left")
        
        tk.Label(descuentos_frame, textvariable=self.descuentos_var,
                font=self.body_font,
                bg=self.colors["surface"],
                fg=self.colors["success"]).pack(side="right")
        
        # Domicilio
        domicilio_frame = tk.Frame(total_container, bg=self.colors["surface"], pady=8)
        domicilio_frame.pack(fill="x")
        
        tk.Label(domicilio_frame, text="Domicilio:", 
                font=self.body_font,
                bg=self.colors["surface"],
                fg=self.colors["text_secondary"]).pack(side="left")
        
        tk.Label(domicilio_frame, textvariable=self.domicilio_var,
                font=self.body_font,
                bg=self.colors["surface"],
                fg=self.colors["text_primary"]).pack(side="right")
        
        # Separador
        separator = tk.Frame(total_container, height=2, bg=self.colors["border"])
        separator.pack(fill="x", pady=15)
        
        # Total
        total_frame = tk.Frame(total_container, bg=self.colors["surface"], pady=10)
        total_frame.pack(fill="x")
        
        tk.Label(total_frame, text="TOTAL A PAGAR:", 
                font=("Segoe UI", 14, "bold"),
                bg=self.colors["surface"],
                fg=self.colors["text_primary"]).pack(side="left")
        
        tk.Label(total_frame, textvariable=self.total_var,
                font=("Segoe UI", 18, "bold"),
                bg=self.colors["surface"],
                fg=self.colors["primary"]).pack(side="right")
    
    # ==================== FUNCIONALIDADES DEL CARRITO ====================
    
    def agregar_item(self, producto, qty_var):
        """Agregar item al carrito"""
        try:
            cantidad = int(qty_var.get())
            
            if cantidad <= 0:
                messagebox.showwarning("Cantidad inválida", 
                                      f"⚠️ La cantidad '{cantidad}' es inválida.")
                qty_var.set("1")
                return
            
            if producto['precio'] <= 0:
                messagebox.showerror("ERROR CRÍTICO", 
                                    f"❌ Producto con precio inválido: {producto['nombre']}")
                return
            
            # Buscar si el producto ya está en el carrito
            for item in self.carrito:
                if item['nombre'] == producto['nombre']:
                    item['cantidad'] += cantidad
                    break
            else:
                nuevo_item = producto.copy()
                nuevo_item['cantidad'] = cantidad
                self.carrito.append(nuevo_item)
            
            self.actualizar_carrito()
            qty_var.set("1")
            
            # Actualizar contador
            total_items = sum(item['cantidad'] for item in self.carrito)
            self.cart_count_label.config(text=f"{total_items} items")
            
            self.mostrar_notificacion(f"✅ {cantidad}x {producto['nombre']} agregado")
            
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese una cantidad válida")
    
    def actualizar_carrito(self):
        """Actualizar la visualización del carrito"""
        # Limpiar frame actual
        for widget in self.cart_items_frame.winfo_children():
            widget.destroy()
        
        if not self.carrito:
            empty_frame = tk.Frame(self.cart_items_frame, bg=self.colors["surface"],
                                  padx=20, pady=30)
            empty_frame.pack(fill="both", expand=True)
            
            tk.Label(empty_frame, text="🛒", font=("Segoe UI", 48),
                    bg=self.colors["surface"],
                    fg=self.colors["border"]).pack()
            
            tk.Label(empty_frame, text="Tu carrito está vacío",
                    font=self.body_font,
                    bg=self.colors["surface"],
                    fg=self.colors["text_secondary"]).pack(pady=10)
            
            tk.Label(empty_frame, text="Agrega productos del menú",
                    font=self.small_font,
                    bg=self.colors["surface"],
                    fg=self.colors["text_secondary"]).pack()
            return
        
        for item in self.carrito:
            # Item del carrito con estilo de card
            item_card = tk.Frame(self.cart_items_frame, bg=self.colors["surface"],
                                relief="flat", bd=0, padx=10, pady=8)
            item_card.pack(fill="x", pady=4)
            
            # Contenido
            content_frame = tk.Frame(item_card, bg=self.colors["surface"])
            content_frame.pack(fill="x")
            
            # Nombre y cantidad
            name_frame = tk.Frame(content_frame, bg=self.colors["surface"])
            name_frame.pack(fill="x", pady=(0, 5))
            
            tk.Label(name_frame, text=f"{item['cantidad']}x {item['nombre']}",
                    font=("Segoe UI", 11),
                    bg=self.colors["surface"],
                    fg=self.colors["text_primary"],
                    anchor="w").pack(side="left", fill="x", expand=True)
            
            # Botón eliminar (pequeño)
            eliminar_btn = tk.Button(name_frame, text="✕",
                                   bg=self.colors["surface"],
                                   fg=self.colors["danger"],
                                   font=("Segoe UI", 9),
                                   relief="flat", bd=0,
                                   command=lambda i=item: self.eliminar_item(i))
            eliminar_btn.pack(side="right", padx=(10, 0))
            
            # Precio total
            total_item = item['precio'] * item['cantidad']
            tk.Label(content_frame, text=f"${total_item:,}",
                    font=("Segoe UI", 11, "bold"),
                    bg=self.colors["surface"],
                    fg=self.colors["primary"]).pack(anchor="e")
    
    def eliminar_item(self, item):
        """Eliminar un item específico del carrito"""
        self.carrito = [i for i in self.carrito if i['nombre'] != item['nombre']]
        self.actualizar_carrito()
        total_items = sum(i['cantidad'] for i in self.carrito)
        self.cart_count_label.config(text=f"{total_items} items")
        self.mostrar_notificacion(f"🗑️ {item['nombre']} eliminado")
    
    def mostrar_notificacion(self, mensaje):
        """Mostrar notificación temporal estilo toast"""
        notification = tk.Toplevel(self.root)
        notification.overrideredirect(True)
        notification.configure(bg=self.colors["primary"])
        
        label = tk.Label(notification, text=mensaje, 
                        bg=self.colors["primary"], 
                        fg="white", 
                        font=("Segoe UI", 10, "bold"), 
                        padx=25, pady=12,
                        relief="flat")
        label.pack()
        
        # Posicionar notificación en esquina superior derecha
        x = self.root.winfo_x() + self.root.winfo_width() - notification.winfo_reqwidth() - 20
        y = self.root.winfo_y() + 80
        notification.geometry(f"+{x}+{y}")
        
        # Auto-cerrar después de 2 segundos
        notification.after(2000, notification.destroy)
    
    # ==================== FUNCIONES OBLIGATORIAS ====================
    # (Manteniendo las mismas funciones que ya tenías)
    
    def mostrar_detalles_carrito(self):
        """Mostrar detalles ampliados del carrito"""
        if not self.carrito:
            messagebox.showinfo("Carrito vacío", "No hay productos en el carrito.")
            return
        
        detalles = "📋 DETALLES DEL CARRITO\n"
        detalles += "=" * 40 + "\n\n"
        
        subtotal = 0
        categorias = {"comida": 0, "bebida": 0, "postre": 0}
        
        for item in self.carrito:
            total_item = item['precio'] * item['cantidad']
            detalles += f"• {item['cantidad']}x {item['nombre']}\n"
            detalles += f"  ${item['precio']:,} c/u = ${total_item:,}\n\n"
            
            subtotal += total_item
            categorias[item['categoria']] += item['cantidad']
        
        detalles += "-" * 40 + "\n"
        detalles += f"📊 RESUMEN:\n"
        detalles += f"• Subtotal: ${subtotal:,}\n"
        detalles += f"• Total items: {sum(item['cantidad'] for item in self.carrito)}\n"
        detalles += f"• Productos únicos: {len(self.carrito)}\n"
        detalles += f"• Comidas: {categorias['comida']}\n"
        detalles += f"• Bebidas: {categorias['bebida']}\n"
        detalles += f"• Postres: {categorias['postre']}\n"
        
        messagebox.showinfo("Detalles del Carrito", detalles)
    
    def vaciar_carrito(self):
        """Vaciar el carrito"""
        if not self.carrito:
            return
        
        if messagebox.askyesno("Vaciar carrito", 
                              "¿Estás seguro de vaciar todo el carrito?"):
            self.carrito = []
            self.actualizar_carrito()
            self.limpiar_totales()
            self.cart_count_label.config(text="0 items")
            self.mostrar_notificacion("🗑️ Carrito vaciado")
    
    def limpiar_totales(self):
        """Limpiar los totales mostrados"""
        self.subtotal_var.set("$0")
        self.descuentos_var.set("$0")
        self.domicilio_var.set("$0")
        self.total_var.set("$0")
        self.promos_aplicadas = []
    
    def calcular_subtotal(self, carrito):
        """Calcular subtotal del carrito"""
        subtotal = 0
        for item in carrito:
            subtotal += item['precio'] * item['cantidad']
        return subtotal
    
    def contar_por_categoria(self, carrito, categoria):
        """Contar items por categoría"""
        count = 0
        for item in carrito:
            if item['categoria'] == categoria:
                count += item['cantidad']
        return count
    
    def aplicar_promos(self, carrito, subtotal, cupon, pago, hora):
        """Aplicar todas las promociones"""
        descuento_total = 0
        self.promos_aplicadas = []
        
        # Promo 1: "Combo bebida"
        if (self.contar_por_categoria(carrito, "comida") >= 2 and 
            self.contar_por_categoria(carrito, "bebida") >= 1):
            descuento = subtotal * 0.10
            descuento_total += descuento
            self.promos_aplicadas.append(f"COMBO BEBIDA: -${descuento:,.0f}")
        
        # Promo 2: "Postre más barato gratis"
        if subtotal >= 60000 and self.contar_por_categoria(carrito, "postre") >= 1:
            postre_mas_barato = float('inf')
            nombre_postre_barato = ""
            
            for item in carrito:
                if item['categoria'] == "postre":
                    if item['precio'] < postre_mas_barato:
                        postre_mas_barato = item['precio']
                        nombre_postre_barato = item['nombre']
            
            if postre_mas_barato != float('inf'):
                descuento_total += postre_mas_barato
                self.promos_aplicadas.append(f"POSTRE GRATIS: -${postre_mas_barato:,}")
        
        # Promo 3: Cupón "DOMI20"
        cupon_ingresado = cupon.strip().upper()
        if cupon_ingresado == "DOMI20":
            try:
                hora_str = hora
                if hora_str:
                    hora_num = int(hora_str.split(":")[0])
                    if 18 <= hora_num <= 21:
                        # Requiere pago con tarjeta
                        if pago in ["Crédito", "Débito"]:
                            descuento = subtotal * 0.20
                            descuento_total += descuento
                            self.promos_aplicadas.append(
                                f"CUPÓN DOMI20: -${descuento:,.0f}"
                            )
                        else:
                            self.promos_aplicadas.append(
                                "Cupón DOMI20 requiere tarjeta (Crédito o Débito)"
                            )
                    else:
                        self.promos_aplicadas.append(
                            "Cupón DOMI20 solo válido de 18:00-21:00"
                        )
            except (ValueError, AttributeError):
                pass
        
        return descuento_total
    
    def calcular_domicilio(self, zona, subtotal):
        """Calcular costo de domicilio"""
        if subtotal >= 80000:
            self.promos_aplicadas.append("ENVÍO GRATIS: $0")
            return 0
        
        zona_nombre = zona.split(" - ")[0]
        for z in ZONAS:
            if z.startswith(zona_nombre):
                return ZONAS[z]
        return 0
    
    def calcular_total(self):
        """Calcular total final"""
        if not self.carrito:
            messagebox.showwarning("Carrito vacío", 
                                  "Agregue productos al carrito primero.")
            return
        
        # Verificar precios válidos
        for item in self.carrito:
            if item['precio'] <= 0:
                messagebox.showerror("ERROR", 
                                    f"Producto con precio inválido: {item['nombre']}")
                return
        
        subtotal = self.calcular_subtotal(self.carrito)
        descuentos = self.aplicar_promos(
            self.carrito, 
            subtotal,
            self.cupon_var.get(),
            self.pago_var.get(),
            self.hora_var.get()
        )
        
        domicilio = self.calcular_domicilio(self.zona_var.get(), subtotal)
        total = subtotal - descuentos + domicilio
        
        # Actualizar variables
        self.subtotal_var.set(f"${subtotal:,}")
        self.descuentos_var.set(f"-${descuentos:,}")
        self.domicilio_var.set(f"${domicilio:,}")
        self.total_var.set(f"${total:,}")
        
        self.mostrar_resumen_calculo(subtotal, descuentos, domicilio, total)
    
    def mostrar_resumen_calculo(self, subtotal, descuentos, domicilio, total):
        """Mostrar resumen del cálculo"""
        resumen = f"✅ CÁLCULO COMPLETADO\n"
        resumen += "=" * 35 + "\n\n"
        resumen += f"• Subtotal:    ${subtotal:>10,}\n"
        resumen += f"• Descuentos: -${descuentos:>9,}\n"
        resumen += f"• Domicilio:   ${domicilio:>10,}\n"
        resumen += f"• Total:       ${total:>10,}\n\n"
        
        if self.promos_aplicadas:
            resumen += "🎁 PROMOCIONES:\n"
            for promo in self.promos_aplicadas:
                resumen += f"  ✓ {promo}\n"
        
        messagebox.showinfo("Resumen del Cálculo", resumen)
    
    def generar_ticket(self):
        """Generar ticket de venta"""
        if not self.carrito:
            messagebox.showwarning("Carrito vacío", "No hay productos en el carrito.")
            return
        
        if self.total_var.get() == "$0":
            self.calcular_total()
        
        ticket_window = tk.Toplevel(self.root)
        ticket_window.title("🧾 TICKET - DOMIFLASH")
        ticket_window.geometry("500x700")
        ticket_window.configure(bg=self.colors["background"])
        
        # Frame principal
        main_frame = tk.Frame(ticket_window, bg="white", padx=30, pady=30)
        main_frame.pack(fill="both", expand=True)
        
        # Encabezado
        tk.Label(main_frame, text="DOMIFLASH", 
                font=("Courier New", 24, "bold"),
                bg="white").pack()
        tk.Label(main_frame, text="Ticket de Venta", 
                font=("Courier New", 12),
                bg="white").pack(pady=5)
        tk.Label(main_frame, text="="*40, 
                font=("Courier New", 10),
                bg="white").pack(pady=10)
        
        # Información
        info = f"""Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M')}
Zona: {self.zona_var.get().split(' - ')[0]}
Pago: {self.pago_var.get()}
"""
        tk.Label(main_frame, text=info, 
                font=("Courier New", 10), justify="left",
                bg="white").pack(anchor="w", pady=10)
        
        # Productos
        tk.Label(main_frame, text="PRODUCTOS:", 
                font=("Courier New", 11, "bold"),
                bg="white").pack(anchor="w", pady=5)
        
        for item in self.carrito:
            total_item = item['precio'] * item['cantidad']
            producto_text = f"{item['cantidad']}x {item['nombre'][:20]} ${total_item:,}"
            tk.Label(main_frame, text=producto_text, 
                    font=("Courier New", 9),
                    bg="white").pack(anchor="w")
        
        tk.Label(main_frame, text="-"*40, 
                font=("Courier New", 10),
                bg="white").pack(pady=10)
        
        # Totales
        totales_text = f"""Subtotal:   ${self.subtotal_var.get()[1:]}
Descuentos: -${self.descuentos_var.get()[2:]}
Domicilio:  ${self.domicilio_var.get()[1:]}
{"="*40}
TOTAL:      ${self.total_var.get()[1:]}
"""
        tk.Label(main_frame, text=totales_text, 
                font=("Courier New", 10),
                bg="white").pack(anchor="w")
        
        # Botón cerrar
        tk.Button(main_frame, text="CERRAR", 
                 bg=self.colors["primary"],
                 fg="white",
                 font=self.button_font,
                 relief="flat",
                 padx=20, pady=10,
                 command=ticket_window.destroy).pack(pady=20)
    
    def finalizar_compra(self):
        """Finalizar la compra"""
        if not self.carrito:
            messagebox.showwarning("Carrito vacío", "No hay productos en el carrito.")
            return
        
        if self.total_var.get() == "$0":
            self.calcular_total()
        
        total_text = self.total_var.get()
        
        confirmacion = messagebox.askyesno("CONFIRMAR COMPRA", 
                                          f"TOTAL: {total_text}\n\n"
                                          f"¿Finalizar compra?")
        
        if confirmacion:
            messagebox.showinfo("¡COMPRA EXITOSA!", 
                              f"Pedido confirmado por {total_text}\n\n"
                              f"Tiempo estimado: 35-50 minutos\n"
                              f"¡Gracias por elegir DomiFlash!")
            
            self.generar_ticket()
            
            # Reiniciar
            self.carrito = []
            self.actualizar_carrito()
            self.limpiar_totales()
            self.cupon_var.set("")
            self.cart_count_label.config(text="0 items")

def main():
    """Función principal"""
    root = tk.Tk()
    
    # Intentar configurar icono
    try:
        root.iconbitmap(default='')
    except:
        pass
    
    app = DomiFlashApp(root)
    root.mainloop()

if __name__ == "__main__":
    print("=" * 60)
    print("🚀 FAST FOOD POS - DOMIFLASH")
    print("=" * 60)
    print("\nCARACTERÍSTICAS:")
    print("1. ✅ 14 productos con imágenes/emojis")
    print("2. ✅ Sistema de carrito completo")
    print("3. ✅ 4 promociones implementadas")
    print("4. ✅ Interfaz responsiva y ajustable")
    print("5. ✅ Ticket de venta")
    print("\nREQUISITO: pip install pillow (opcional para imágenes)")
    print("=" * 60)
    
    main()