"""Genera HTML estático con enlaces que funcionan incluso sin JavaScript."""
from pathlib import Path
from urllib.parse import quote
from html import escape
import json, shutil, os
root=Path(__file__).resolve().parent
d=json.loads((root/'config/comercial.json').read_text(encoding='utf-8'))
out=root/'dist'
out.mkdir(exist_ok=True)
shutil.copytree(root/'public',out,dirs_exist_ok=True)
def button(label,msg=None,style='btn'):
    url='https://wa.me/'+d['phone']+'?text='+quote(msg or d['general'],safe='')
    return f'<a class="{style}" href="{url}">{escape(label)}</a>'
def img(name,alt,lazy=True):
    return f'<img src="{name}.webp" alt="{escape(alt)}" '+('loading="lazy"' if lazy else 'fetchpriority="high"')+'>'
def links():
    return ''.join(f'<a href="#{key}">{label}</a>' for key,label in [('inicio','Inicio'),('nosotros','Nosotros'),('menu','Menú'),('servicios','Servicios'),('galeria','Galería'),('preguntas','Preguntas frecuentes'),('contacto','Contacto')])
cards=''
for m in d['menus']:
    name=m['name']
    items=''.join(f'<li>{i}</li>' for i in m['items'])
    cards+=f'<article><h3>{name}</h3><p>{m["desc"]}</p><ul>{items}</ul>'+button('Me interesa este menú',f'Hola, Parrilla Grill Neiva. Me interesa la opción {name} que vi en su página web. Me gustaría recibir más información.','textlink')+'</article>'
events=''
for name,desc in d['events']:
    events+=f'<article><h3>{name}</h3><p>{desc}</p>'+button('Solicitar información',f'Hola, Parrilla Grill Neiva. Vi la sección de {name.lower()} en su página web. Me gustaría consultar disponibilidad y cotización para mi evento.','textlink')+'</article>'
gallery=''
for name,caption in [('barril','El parrillero y su barril'),('platos','Platos listos para compartir'),('parrillero','La mesa de un evento')]:
    gallery+=f'<a class="photo" href="{name}.webp">'+img(name,caption)+f'<span>{caption}</span></a>'
faq=''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in d['faq'])
exp=''.join(f'<div><h3>{n}</h3><p>{t}</p></div>' for n,t in d['experience'])
prices=' · '.join(f'<strong>{p} COP</strong> {v}' for p,v in zip(d['prices'],['sin entrada','con entrada']))
domain=os.environ.get('SITE_URL',d['domain']).rstrip('/')
title='Parrilla Grill Neiva | Asados al barril para eventos'
desc='Conoce los menús, precios y condiciones de Parrilla Grill Neiva. Catering para bodas, cumpleaños y eventos desde 12 personas en Neiva y sus alrededores.'
schema=json.dumps({'@context':'https://schema.org','@type':'FoodEstablishment','name':'Parrilla Grill Neiva – Asados al Barril','description':desc,'areaServed':'Neiva y sus alrededores','telephone':'+'+d['phone'],'url':domain,'image':domain+'/evento.webp','sameAs':[d['ig'],d['fb']]},ensure_ascii=False)
html=f'''<!doctype html><html lang="es-CO"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{domain}/"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:url" content="{domain}/"><meta property="og:image" content="{domain}/evento.webp"><link rel="icon" href="logo.webp"><link rel="stylesheet" href="style.css"><script type="application/ld+json">{schema}</script><script src="ui.js" defer></script><body><a class="skip" href="#principal">Saltar al contenido</a><header><a class="brand" href="#inicio">{img('logo','',False)}Parrilla Grill Neiva</a><nav aria-label="Principal">{links()}</nav>{button('Cotiza tu evento',d['quote'],'small')}<button class="toggle" aria-expanded="false" aria-label="Abrir navegación">Menú</button></header>
<main id="principal"><section id="inicio" class="hero"><div class="intro"><div class="eyebrow">Asados al barril · {d['city']}</div><h1>El fuego nos inspira.<br><em>El sabor nos distingue.</em></h1><p>Cortes seleccionados, preparaciones al barril y el sabor artesanal de Parrilla Grill Neiva para tus celebraciones.</p><div class="actions">{button('Cotiza tu evento',d['quote'])}<a class="outline" href="#menu">Descubre nuestro menú</a></div></div><figure>{img('platos','Platos de asado servidos por Parrilla Grill Neiva en un evento',False)}<figcaption>Servicio de Parrilla Grill Neiva</figcaption></figure></section>
<div class="strip"><span>Desde 12 personas</span><span>Preparaciones al barril</span><span>Servicio para eventos</span><span>Neiva y alrededores</span></div>
<section id="nosotros" class="story wrap"><figure>{img('barril','Parrillero de la casa junto al barril de cocción')}</figure><div><div class="eyebrow">Nuestra historia</div><h2>Mucho más que un asado.</h2><p>Parrilla Grill Neiva nació del amor por los asados y por esas reuniones de familia y amigos que se alargan alrededor de la mesa.</p><p>Llevamos esa misma idea a cada celebración en Neiva. Mientras compartes con tus invitados, nosotros cuidamos los cortes, el punto del barril y los detalles de cada plato.</p></div></section>
<section class="wrap"><h2>La experiencia al barril.</h2><div class="four">{exp}</div></section>
<section id="menu" class="paper"><div class="wrap"><div class="eyebrow">Nuestro menú</div><h2>Descubre nuestras experiencias al barril.</h2><p>Tres propuestas gastronómicas, una misma pasión por el sabor.</p><div class="grid">{cards}</div><div class="price">{button('Consulta nuestros precios por WhatsApp',d['quote'])}</div><h3>El comienzo de una gran experiencia.</h3><p>{" · ".join(d['starters'])}.</p><p>Las entradas adicionales se cotizan según las opciones y cantidades elegidas.</p></div></section>
<section id="servicios" class="wrap"><div class="eyebrow">Nuestros servicios</div><h2>Una experiencia para cada celebración.</h2><div class="grid">{events}</div></section>
<section id="galeria" class="wrap"><div class="eyebrow">Galería</div><h2>Momentos que se disfrutan.</h2><div class="gallery">{gallery}</div></section>
<section class="wrap"><h2>Cómo funciona nuestro servicio.</h2><ol class="four"><li><h3>Elige tu experiencia</h3>Explora las tres opciones de menú.</li><li><h3>Cuéntanos sobre tu evento</h3>Comparte fecha, ubicación e invitados por WhatsApp.</li><li><h3>Confirma tu reserva</h3>Acuerda la fecha y realiza el anticipo.</li><li><h3>Disfruta el momento</h3>Comparte el sabor del barril con tus invitados.</li></ol></section>
<section class="feature"><div>{img('evento','Parrillero con los platos preparados para servir')}</div><div class="copy"><h2>Tu próxima celebración merece una gran experiencia.</h2><p>Cuéntanos qué tienes en mente y permítenos acompañarte con el auténtico sabor de nuestros asados al barril. Te brindaremos una atención personalizada para organizar una experiencia especial para ti y tus invitados.</p><ul><li>Eventos desde 12 personas.</li><li>Atención personalizada.</li><li>Tres experiencias gastronómicas.</li><li>Neiva y sus alrededores.</li><li>Servicio bajo reserva.</li></ul>{button('Hablemos de tu evento',d['quote'])}<p>Contáctanos directamente por WhatsApp para consultar disponibilidad, recibir asesoría y solicitar tu cotización.</p></div></section>
<section id="catalogo" class="wrap catalog">{img('portada','Portada del catálogo Experiencia al Barril')}<div class="copy"><div class="eyebrow">Catálogo digital</div><h2>Lleva el sabor contigo.</h2><div class="actions"><a class="btn" href="catalogo.pdf">Ver catálogo</a><a class="outline" href="catalogo.pdf" download>Descargar PDF</a><a class="textlink" href="https://wa.me/?text={quote(domain+'/catalogo.pdf',safe='')}">Compartir catálogo</a></div></div></section>
<section id="contacto" class="wrap"><div class="eyebrow">Cobertura y atención</div><h2>Llevamos nuestra pasión a tu celebración.</h2><p>Atendemos en Neiva y sus alrededores. El transporte fuera del casco urbano tiene un costo adicional.</p><p>{d['hours']}</p><div class="actions">{button('Consultar disponibilidad',d['quote'])}{button('Cotizar por WhatsApp',d['quote'],'outline')}</div></section>
<section id="preguntas" class="wrap"><h2>Preguntas frecuentes.</h2>{faq}</section>
<section class="end wrap"><h2>Los mejores momentos se comparten alrededor de una buena parrilla.</h2><p>Permítenos formar parte de tu próxima celebración.</p><div class="actions">{button('Planeemos tu celebración',d['quote'])}<a href="#menu" class="outline">Explorar nuestro menú</a></div></section></main>
<footer><div>{img('logo','Parrilla Grill Neiva')}<strong>Parrilla Grill Neiva – Asados al Barril.</strong><p>Pasión por el fuego. Amor por el sabor.</p><p>Neiva, Huila, Colombia · Bajo reserva</p></div><div>{links()}<a href="#catalogo">Catálogo</a><a href="#preguntas">Condiciones del servicio</a></div><div>{button('Contáctanos',None,'textlink')}<a href="https://wa.me/{d['phone']}">+57 322 336 1560</a><a href="{d['ig']}">Instagram</a><a href="{d['fb']}">Facebook</a><p>© <span id="year">2026</span> Parrilla Grill Neiva</p></div></footer>{button('WhatsApp',None,'float')}<dialog aria-label="Fotografía ampliada"><button autofocus>Cerrar</button><img alt=""></dialog></body></html>'''
(out/'index.html').write_text(html, encoding='utf-8')
(out/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {domain}/sitemap.xml\n', encoding='utf-8')
(out/'sitemap.xml').write_text(f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{domain}/</loc></url></urlset>', encoding='utf-8')
