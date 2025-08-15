from pywebio import*
from pywebio.input import *
from pywebio.output import*
from pywebio import start_server
from pywebio import config
css="""
body {
    margin: 5px;
    padding: 0;
    background-color:black;
    box-shadow: 0 4px 4px #EF9815;
    color:#EF9815
}
@import url('https://fonts.googleapis.com/css2?family=Amiri:ital,wght@0,400;0,700;1,400;1,700&family=Aref+Ruqaa:wght@400;700&family=IBM+Plex+Sans+Arabic:wght@100;200;300;400;500;600;700&family=Playwrite+HU:wght@100..400&family=Reem+Kufi:wght@400..700&display=swap');
#h2{
font-family: "IBM Plex Sans Arabic", sans-serif;
  }
#paragraph{
font-family: "IBM Plex Sans Arabic", sans-serif;
 color:#EF9815
}
#y{
width:40%
float:right
}
#sora{
font-weight: bold
}
#img{
width: 900px;
height: 200px;
border-radius: 4px;
}

"""
@config(css_style=css)
def app():
    put_text("wail boudani")
    put_html("""
       <img id='img' src="https://tse3.mm.bing.net/th/id/OIP.sB9Dprg1gQrs7bqY1o8FrAHaE7?r=0&rs=1&pid=ImgDetMain&o=7&rm=3'" alt="logo">
       <h2 id="h2">المصحف المرتل</h2>
             <p id=paragraph> باسم الله الرحمن الرحيم</p>
             <ul>
                 <li>حفظ القرءان الكريم</li>
                 <li>إستماع  للقرأن</li>
                 <li>تدبر القرأن</li>
             <details id=y> 
                  <summary>الإستماع إلى القرأن الكريم</summary>
                   <details id=t> 
                         <summary id=sora>سورة الفاتحة</summary>
                         <p>صوت الشيخ ماهر المعيقلي</p>
                         <audio controls>
                         <source src="https://server12.mp3quran.net/maher/001.mp3" type="audio/mp3">
                         </audio>
                         <p>صوت عبد الصمد عبد الباسط </p>
                         <audio controls>
                         <source src="https://server7.mp3quran.net/basit/Almusshaf-Al-Mojawwad/001.mp3" type="audio/mp3">
                         </audio>
                  </details>
                   <details id=t> 
                         <summary id=sora>سورة البقرة</summary>
                         <p>صوت الشيخ ماهر المعيقلي</p>
                         <audio controls>
                         <source src="https://server12.mp3quran.net/maher/002.mp3" type="audio/mp3">
                         </audio>
                         <p>صوت عبد الصمد عبد الباسط </p>
                         <audio controls>
                         <source src="https://server7.mp3quran.net/basit/Almusshaf-Al-Mojawwad/002.mp3" type="audio/mp3">
                         </audio>
                  </details>
                  <details id=t> 
                         <summary id=sora>سورة أل عمران</summary>
                         <p>صوت الشيخ ماهر المعيقلي</p>
                         <audio controls>
                         <source src="https://server12.mp3quran.net/maher/003.mp3" type="audio/mp3">
                         </audio>
                         <p>صوت عبد الصمد عبد الباسط </p>
                         <audio controls>
                         <source src="https://server7.mp3quran.net/basit/Almusshaf-Al-Mojawwad/003.mp3" type="audio/mp3">
                         </audio>
                  </details>
             </details>
             </ul>
    """).style('direction:rtl;text-align:right')
start_server(app ,port="30505" ,debug=True)