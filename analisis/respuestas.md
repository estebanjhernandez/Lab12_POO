# Bitácora del laboratorio

1. ¿Qué breakpoint colocaste y qué valores de `cantidad` y `_stock` observaste?

Breakpoint en inventario_con_error.py. linea 11: en la línea if cantidad > 0 and cantidad >= self._stock: (o en self._stock -= cantidad) y en el print de la linea 22. 
Se observa cantidad = 5 y self._stock = 3. Como 5 > 0 y 5 >= 3 se evalúan como True, descuenta y self._stock pasa de 3 a -2.

2. ¿Cuál era la condición defectuosa de `inventario_con_error.py`? ¿Por qué permitía un stock negativo?

La condición defectuosa estaba en la línea if cantidad > 0 and cantidad >= self._stock porque usa >= en lugar de <=.

la condición exigía que la cantidad a vender fuera mayor o igual al stock disponible, justo al revés de lo que corresponde. Al cumplir esa condición, se ejecuta self._stock -= cantidad cuando había menos unidades o 0 unidades, dejando el stock negativo

3. ¿Cómo comprobaste que tu corrección funciona, incluido el caso límite de vender exactamente el stock?

Se cambió la condición de >= a <= entre los parámetros de cantidad y self._stock con artículo termo, 3 y vender(5), que devuelve False y mantiene el stock en 3

4. Describe una prueba pytest que falló, qué significó y cómo la resolviste.

en 02_pedidos se reportó collected 0 items, lo cuál significaba que python no reconoció ninguna función de prueba porque test_pedido estaba vacio y por ende no habian funciones (def) que leer, entonces cree las funciones necesarias dentro la clase y ejecuté el comando python -m pytest -v desde la carpeta del ejercicio

5. ¿Qué hace `from producto import Producto` y desde qué carpeta ejecutaste el programa?

importa la clase Producto desde el archivo producto.py para poder crear y usar instancias de Producto en otro archivo como pedido.py o main.py. Ejecuté el programa en el directorio \Lab12_POO\02_pedidos 