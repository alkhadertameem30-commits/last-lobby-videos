# join the parts, add the sound, check, make the zip
cd ~/long/v30; bad=0; rm -f list.txt; for i in $(seq -w 0 39); do n=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $i.mp4); w=900; [ $i = 39 ] && w=582; [ "$n" = "$w" ] || { echo "part $i has $n frames"; bad=1; }; echo "file '$PWD/$i.mp4'" >> list.txt; done; [ $bad = 1 ] && exit 1
O=~/long/out; F="$O/1 Zombie vs 1000 People.mp4"
ffmpeg -y -v error -f concat -safe 0 -i list.txt -i $O/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -movflags +faststart -metadata title="1 Zombie vs 1000 People" "$O/film.tmp.mp4" && mv "$O/film.tmp.mp4" "$F"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration,nb_frames,bit_rate,color_space -show_entries format=duration,size,bit_rate -of default=nw=1 "$F"
cp ~/long/code/town/post.txt "$O/title and description.txt"; cp ~/long/cov/c1.jpg "$O/1 Zombie vs 1000 People cover.jpg"
cd $O && rm -f *.zip && zip -q -0 "1 Zombie vs 1000 People.zip" "1 Zombie vs 1000 People.mp4" "1 Zombie vs 1000 People cover.jpg" "title and description.txt"; ls -la $O
