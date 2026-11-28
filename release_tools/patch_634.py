import zipfile, hashlib, json, os, subprocess, base64, ast
from pathlib import Path
def replace(s,a,b):
    assert s.count(a)==1, a[:120]
    return s.replace(a,b)
def patch(s):
    s=s.replace('6.3.3','6.3.4')
    s=replace(s,"filename=allowed[url]),","filename=allowed[url],changelog=str(data.get('changelog') or 'Описание изменений отсутствует')[:4000]),")
    s=replace(s,"Request(ONLINE_MANIFEST,headers=", "Request(ONLINE_MANIFEST+'?v='+str(time.time_ns()),headers=")
    s=replace(s,"'Cache-Control':'no-cache'","'Cache-Control':'no-cache, no-store, max-age=0','Pragma':'no-cache'")
    s=replace(s,"class DockButton(AnimatedButton):","""class DockButton(AnimatedButton):
 def set_update_available(self,on):
  self.update_available=bool(on)
  if not hasattr(self,'update_pulse'):
   self.update_pulse=QTimer(self);self.update_pulse.setInterval(33);self.update_pulse.timeout.connect(self.update)
  if on:self.update_pulse.start()
  else:self.update_pulse.stop()
  self.setToolTip('Доступно обновление. Пожалуйста, обновитесь.' if on else '')
  self.update()
 def paintEvent(self,e):
  super().paintEvent(e)
  if not getattr(self,'update_available',False):return
  p=QPainter(self);p.setRenderHint(QPainter.RenderHint.Antialiasing);p.setPen(Qt.PenStyle.NoPen)
  x=self.width()-15;y=self.height()/2;v=(1+math.sin(time.monotonic()*3))/2 if animations_on() else 0
  c=tone('#69b6ff');c.setAlpha(int(35+45*(1-v)));p.setBrush(c);r=6+5*v;p.drawEllipse(QPointF(x,y),r,r)
  c=tone('#69b6ff');p.setBrush(c);p.drawEllipse(QPointF(x,y),4.5,4.5);p.end()
""")
    s=replace(s,"self.online_events=queue.Queue();","self.online_auto= self.vars.setdefault('online_auto_check',Var('1'));self.online_notified=set();self.online_startup=False;self.online_downloading=False;self.online_events=queue.Queue();")
    s=replace(s,";QTimer.singleShot(8000,self.online_check)","")
    s=replace(s,"if marker.read_text(encoding='utf-8').strip()=='6.3.4-online-update':return","if marker.read_text(encoding='utf-8').strip()=='6.3.4-online-update':\n    self.online_after_intro();return")
    s=replace(s,"except OSError as exc:QMessageBox.warning(self,'Что нового',str(exc))","except OSError as exc:QMessageBox.warning(self,'Что нового',str(exc))\n  self.online_after_intro()")
    pos=s.index(" def online_ui(self,l):")
    end=s.index(" def online_check(self,manual=False):",pos)
    s=s[:pos]+''' def online_after_intro(self):
  if self.online_auto.get()!='0':
   self.online_startup=True;QTimer.singleShot(400,self.online_check)
 def online_sync(self):
  item=self.online_item;self.nav['Настройки'].set_update_available(bool(item))
  if self.page=='Настройки' and hasattr(self,'online_install'):
   self.online_label.setText(self.online_status)
   self.online_latest.setText(item['version'] if item else ('…' if self.online_busy else ONLINE_VERSION if self.online_status=='Установлена последняя версия' else '—'))
   self.online_install.setEnabled(bool(item) and not self.online_busy)
   self.online_news.setEnabled(bool(item) and not self.online_busy)
   self.online_check_button.setEnabled(not self.online_busy)
   if not self.online_downloading:self.online_bar.hide()
 def online_ui(self,l):
  row=QHBoxLayout()
  for title,value in [('Установлена',ONLINE_VERSION),('На сервере','—')]:
   f,fl=self.card();fl.addWidget(self.lab(title,'muted'));v=self.lab(value,'metric');fl.addWidget(v);row.addWidget(f,1)
   if title=='На сервере':self.online_latest=v
  l.addLayout(row)
  self.online_label=self.lab(self.online_status,'muted');self.online_label.setWordWrap(True);l.addWidget(self.online_label)
  self.online_bar=QProgressBar();self.online_bar.setRange(0,100);self.online_bar.setFixedHeight(15);self.online_bar.hide();l.addWidget(self.online_bar)
  self.online_install=self.button('Скачать и установить',self.online_start,'primary','download');l.addWidget(self.online_install)
  self.online_news=self.button('Что нового',self.online_offer,ic='history');l.addWidget(self.online_news)
  self.online_check_button=self.button('Проверить обновления',lambda:self.online_check(True),ic='download');l.addWidget(self.online_check_button)
  row=QHBoxLayout();row.addWidget(self.lab('Проверять при запуске','section'));row.addStretch();switch=ThemeSwitch(self.online_auto.get()!='0');switch.setAccessibleName('Проверять обновления при запуске');switch.toggled.connect(lambda on:(self.online_auto.set('1' if on else '0'),self.save()));row.addWidget(switch);l.addLayout(row)
  l.addWidget(self.lab('Проверка GitHub выполняется в фоне. Ручная установка ZIP сохранена.','muted'));self.online_sync()
 def online_set_status(self,value):
  self.online_status=value;self.online_sync()
 def online_offer(self):
  if not self.online_item or self.online_busy:return
  item=dict(self.online_item);d,l=self.modal_card('Доступно обновление!','download');d.setMinimumWidth(440);d.setMaximumWidth(590)
  mark=QLabel();mark.setAlignment(Qt.AlignmentFlag.AlignCenter);mark.setPixmap(music_badge(72,'download').pixmap(72,72));l.addWidget(mark)
  label=self.lab('Ahster Software Update · Stable','muted');label.setAlignment(Qt.AlignmentFlag.AlignCenter);l.addWidget(label)
  row=QHBoxLayout()
  for title,value in [('Установлена',ONLINE_VERSION),('Новая версия',item['version'])]:
   f,fl=self.card();fl.addWidget(self.lab(title,'muted'));fl.addWidget(self.lab(value,'metric'));row.addWidget(f,1)
  l.addLayout(row);l.addWidget(self.lab('Что нового','section'))
  notes=QPlainTextEdit();notes.setReadOnly(True);notes.setPlainText(item['changelog']);notes.setMinimumHeight(100);notes.setMaximumHeight(180);l.addWidget(notes)
  label=self.lab('Пожалуйста, обновите приложение до последней версии.','muted');label.setWordWrap(True);l.addWidget(label)
  row=QHBoxLayout();row.addWidget(self.button('Позже',d.reject));row.addWidget(self.button('Обновить сейчас',d.accept,'primary','download'),1);l.addLayout(row)
  if animations_on(self):
   anim=QVariantAnimation(d);anim.setDuration(2400);anim.setStartValue(0.65);anim.setKeyValueAt(.5,1.);anim.setEndValue(.65);anim.setLoopCount(-1);eff=QGraphicsOpacityEffect(mark);mark.setGraphicsEffect(eff);anim.valueChanged.connect(eff.setOpacity);anim.start()
  ok=d.exec()==QDialog.DialogCode.Accepted;d.deleteLater()
  if ok:self.show_page('Настройки');self.online_start()
'''+s[end:]
    s=replace(s,"self.online_busy=True;item=dict(self.online_item);","self.online_busy=True;self.online_downloading=True;item=dict(self.online_item);")
    s=replace(s,"   self.online_busy=False\n   if kind=='checked':","   self.online_busy=False;self.online_downloading=False\n   if kind=='checked':")
    s=replace(s,"    if self.online_item and not manual:self.notify('Доступно обновление',status+' · Откройте настройки')","""    startup=self.online_startup;self.online_startup=False
    if self.online_item and startup and self.online_item['version'] not in self.online_notified:
     self.online_notified.add(self.online_item['version']);QTimer.singleShot(0,self.online_offer)
    elif self.online_item and manual:QTimer.singleShot(0,self.online_offer)""")
    s=replace(s,"msg,manual=value;self.online_item=None;","msg,manual=value;self.online_startup=False;self.online_item=None;")
    s=replace(s,"   if self.page=='Настройки' and hasattr(self,'online_install'):\n    self.online_install.setEnabled(bool(self.online_item));self.online_bar.hide()","   self.online_sync()")
    s=replace(s,"slides=[('Исправленные иконки докбара','Каждый значок теперь связан с названием раздела.'),('Онлайн-обновления','Проверяйте новые версии в настройках и скачивайте их прямо из приложения.'),('Проверка SHA-256','Перед установкой проверяется целостность скачанного архива. Ручная установка ZIP сохранена.')]","slides=[('Индикатор обновления','Пульсирующий индикатор возле настроек напоминает о новой версии.'),('Автоматическая проверка','Проверка GitHub после заставки без устаревшего кеша.'),('Что нового до установки','Список изменений с сервера, сравнение версий и кнопки обновления.')]")
    compile(s,'app.py','exec')
    return s
if __name__=='__main__':
    config=json.loads(base64.b64decode(subprocess.check_output(['gh','api','repos/'+os.environ['GH_REPO']+'/contents/latest.json','--jq','.content'])))
    assert config['version']=='6.3.3'
    for platform,key,prefix in [('Windows','windows_x64',''),('Mac','macos_arm64','MusicExperiment_Mac_Update/')]:
        src=Path(f'MusicExperiment_6.3.3_{platform}_Update.zip')
        dst=Path(f'MusicExperiment_6.3.4_{platform}_Update.zip')
        assert hashlib.sha256(src.read_bytes()).hexdigest()==config['platforms'][key]['sha256']
        with zipfile.ZipFile(src) as old, zipfile.ZipFile(dst,'w',compression=zipfile.ZIP_DEFLATED) as new:
            assert prefix+'app.py' in old.namelist()
            for info in old.infolist():
                data=old.read(info.filename)
                name=info.filename.removeprefix(prefix)
                if name=='app.py':data=patch(data.decode()).encode()
                elif name in ('local_update.py','mac_update.py','Build_PKG.command'):
                    data=data.replace(b'6.3.3',b'6.3.4')
                    if name.endswith('.py'):compile(data,name,'exec')
                new.writestr(info,data)
            new.writestr(prefix+'RELEASE_6.3.4.txt','Online Experience: update indicator, startup check, release notes, cache bypass.\n')
        with zipfile.ZipFile(dst) as z:assert z.testzip() is None
        config['platforms'][key]={'url':f"https://github.com/{os.environ['GH_REPO']}/releases/download/v6.3.4/{dst.name}",'sha256':hashlib.sha256(dst.read_bytes()).hexdigest()}
    config.update(version='6.3.4',enabled=True,mandatory=False,changelog='Индикатор обновления в докбаре.\nАвтоматическая проверка GitHub при запуске.\nОкно с описанием изменений до установки.\nСравнение версий и настройка автоматической проверки.\nЗапрос конфигурации без устаревшего кеша.')
    Path('latest.json').write_text(json.dumps(config,indent=2,ensure_ascii=False)+'\n')
