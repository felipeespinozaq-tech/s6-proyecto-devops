# Imagen oficial ligera basada en Alpine Linux para Nginx
FROM nginx:alpine

# Configuracion de proxy inverso hacia el servicio api en la red interna
COPY default.conf /etc/nginx/conf.d/default.conf

# Interfaz web del catalogo local de documentos, categorias y estado
COPY src/index.html /usr/share/nginx/html/index.html

# Puerto interno de escucha de Nginx
EXPOSE 80
