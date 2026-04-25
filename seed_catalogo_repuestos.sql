BEGIN;

-- 1) Insertar categorias base (solo si no existen por nombre)
WITH categorias_base(nombre) AS (
    VALUES
        ('Motor'),
        ('Frenos'),
        ('Suspension'),
        ('Direccion'),
        ('Transmision'),
        ('Electrico'),
        ('Iluminacion'),
        ('Enfriamiento'),
        ('Filtracion'),
        ('Escape'),
        ('Carroceria'),
        ('Sensores')
)
INSERT INTO categorias (nombre)
SELECT cb.nombre
FROM categorias_base cb
LEFT JOIN categorias c
    ON lower(trim(c.nombre)) = lower(trim(cb.nombre))
WHERE c.id IS NULL;

-- 2) (Recomendado) indice unico para evitar nombres+marca duplicados
CREATE UNIQUE INDEX IF NOT EXISTS uq_catalogo_repuestos_nombre_marca
ON catalogo_repuestos (lower(trim(nombre)), lower(trim(marca)));

-- 3) Generar 1200 repuestos de catalogo con datos coherentes
WITH
cat_ids AS (
    SELECT array_agg(id ORDER BY id) AS ids
    FROM categorias
),
base_partes AS (
    SELECT ARRAY[
        'Filtro de Aceite','Filtro de Aire','Filtro de Combustible','Bomba de Agua','Bomba de Aceite',
        'Bomba de Gasolina','Termostato','Radiador','Ventilador de Radiador','Alternador',
        'Motor de Arranque','Bujia','Bobina de Encendido','Cable de Bujias','Sensor de Oxigeno',
        'Sensor MAP','Sensor MAF','Sensor CKP','Sensor CMP','Sensor de Temperatura',
        'Pastilla de Freno Delantera','Pastilla de Freno Trasera','Disco de Freno Delantero','Disco de Freno Trasero',
        'Tambor de Freno','Cilindro Maestro','Caliper de Freno','Liquido de Freno DOT4','ABS Sensor',
        'Amortiguador Delantero','Amortiguador Trasero','Resorte de Suspension','Rotula Inferior',
        'Rotula Superior','Terminal de Direccion','Cremallera de Direccion','Bieleta Estabilizadora',
        'Buje de Horquilla','Soporte de Motor','Soporte de Caja',
        'Kit de Embrague','Disco de Embrague','Collarin de Embrague','Bomba de Embrague',
        'Bomba Auxiliar de Embrague','Homocinetica','Tripoide','Reten de Ciguenal','Reten de Eje',
        'Correa de Distribucion','Tensor de Distribucion','Cadena de Tiempo','Polea Tensora',
        'Correa de Accesorios','Polea de Ciguenal','Valvula EGR','Valvula PCV',
        'Mofle Intermedio','Silenciador Trasero','Catalizador',
        'Faro Delantero Izquierdo','Faro Delantero Derecho','Luz Trasera Izquierda','Luz Trasera Derecha',
        'Neblinera Delantera','Bulbo H4','Bulbo H7','Fusible 15A','Relay 4 Pines',
        'Bateria 12V 60Ah','Bateria 12V 75Ah','Limpiaparabrisas 22','Limpiaparabrisas 18',
        'Empaque de Culata','Empaque de Tapa de Valvulas','Valvula de Admision','Valvula de Escape',
        'Piston STD','Anillos de Piston','Metales de Biela','Metales de Bancada'
    ] AS arr
),
marcas AS (
    SELECT ARRAY[
        'Bosch','Denso','NGK','Valeo','Sachs','SKF','ACDelco','Mann Filter','Mahle','Gates',
        'Dayco','TRW','Brembo','Monroe','KYB','Febi','Delphi','Hella','Hitachi','TYC'
    ] AS arr
),
lineas AS (
    SELECT ARRAY[
        'Standard','Premium','Pro','Heavy Duty','Eco','Performance','OE','Plus'
    ] AS arr
),
data AS (
    SELECT
        gs AS n,
        (SELECT arr[((gs - 1) % array_length(arr, 1)) + 1] FROM base_partes) AS parte,
        (SELECT arr[((gs - 1) % array_length(arr, 1)) + 1] FROM marcas) AS marca,
        (SELECT arr[((gs - 1) % array_length(arr, 1)) + 1] FROM lineas) AS linea
    FROM generate_series(1, 1200) gs
)
INSERT INTO catalogo_repuestos (nombre, descripcion, categoria_id, marca, modelo_compatible)
SELECT
    d.parte || ' ' || d.linea || ' #' || lpad(d.n::text, 4, '0') AS nombre,
    'Repuesto para mantenimiento y reparacion automotriz. Fabricacion de calidad para uso continuo. Codigo interno #' || lpad(d.n::text, 4, '0') AS descripcion,
    ci.ids[((d.n - 1) % array_length(ci.ids, 1)) + 1] AS categoria_id,
    d.marca,
    'Compatible con sedan, hatchback y SUV. Modelos 2005-2024. Verificar motor y chasis antes de instalar.' AS modelo_compatible
FROM data d
CROSS JOIN cat_ids ci
WHERE NOT EXISTS (
    SELECT 1
    FROM catalogo_repuestos cr
    WHERE lower(trim(cr.nombre)) = lower(trim(d.parte || ' ' || d.linea || ' #' || lpad(d.n::text, 4, '0')))
      AND lower(trim(cr.marca)) = lower(trim(d.marca))
);

COMMIT;
