// Основные элементы
const video = document.getElementById('video');
const playBtn = document.getElementById('playBtn');
const playLarge = document.getElementById('playLarge');
const videoOverlay = document.getElementById('videoOverlay');
const volumeSlider = document.getElementById('volumeSlider');
const speedSelect = document.getElementById('speedSelect');
const qualitySelect = document.getElementById('qualitySelect');
const timeDisplay = document.getElementById('timeDisplay');
const motionBlurOverlay = document.getElementById('motionBlurOverlay');
const speedIndicator = document.getElementById('speedIndicator');
const progressContainer = document.getElementById('progressContainer');
const progressBar = document.getElementById('progressBar');
const progressBuffer = document.getElementById('progressBuffer');
const progressPreview = document.getElementById('progressPreview');
const pipBtn = document.getElementById('pipBtn');
const fullscreenBtn = document.getElementById('fullscreenBtn');

let isPlaying = false;
let currentSpeed = 1;
let motionBlurTimeout = null;
let isDragging = false;

// Форматирование времени
function formatTime(seconds) {
    if (isNaN(seconds) || !isFinite(seconds)) return '0:00';
    const mins = Math.floor(seconds / 60);
    const secs = Math.floor(seconds % 60);
    return `${mins}:${secs.toString().padStart(2, '0')}`;
}

// Обновление времени
function updateTime() {
    const current = formatTime(video.currentTime);
    const duration = formatTime(video.duration);
    timeDisplay.textContent = `${current} / ${duration}`;
    
    // Обновление прогресс-бара
    if (video.duration) {
        const progress = (video.currentTime / video.duration) * 100;
        progressBar.style.width = `${progress}%`;
    }
    
    // Обновление буфера
    if (video.buffered.length > 0) {
        const buffered = (video.buffered.end(0) / video.duration) * 100;
        progressBuffer.style.width = `${buffered}%`;
    }
}

// Применение motion blur эффекта
function applyMotionBlur(speed) {
    if (motionBlurTimeout) {
        clearTimeout(motionBlurTimeout);
    }
    
    speedIndicator.textContent = speed + 'x';
    speedIndicator.classList.add('show');
    
    if (speed !== 1) {
        video.style.filter = `blur(${Math.min(2, Math.abs(speed - 1) * 1.5)}px)`;
        motionBlurOverlay.style.opacity = '0.3';
        
        motionBlurTimeout = setTimeout(() => {
            if (parseFloat(speedSelect.value) === 1) {
                video.style.filter = 'blur(0px)';
                motionBlurOverlay.style.opacity = '0';
            }
            speedIndicator.classList.remove('show');
        }, 2000);
    } else {
        video.style.filter = 'blur(0px)';
        motionBlurOverlay.style.opacity = '0';
        speedIndicator.classList.remove('show');
    }
}

// Frame blending имитация
function simulateFrameBlending(speed) {
    if (speed < 1) {
        video.style.transition = 'filter 0.05s ease';
    } else if (speed > 1) {
        video.style.transition = 'filter 0.05s ease';
    }
}

// Переключение воспроизведения
function togglePlay() {
    if (isPlaying) {
        video.pause();
        playBtn.textContent = '▶';
        playLarge.textContent = '▶';
    } else {
        video.play();
        playBtn.textContent = '⏸';
        playLarge.textContent = '⏸';
    }
    isPlaying = !isPlaying;
}

// Установка громкости
function setVolume() {
    video.volume = volumeSlider.value;
}

// Установка скорости с эффектами
function setSpeed() {
    const newSpeed = parseFloat(speedSelect.value);
    currentSpeed = newSpeed;
    video.playbackRate = newSpeed;
    
    applyMotionBlur(newSpeed);
    simulateFrameBlending(newSpeed);
}

// Установка качества (имитация)
function setQuality() {
    const quality = qualitySelect.value;
    console.log('Качество установлено на:', quality + 'p');
}

// Перемотка видео по клику на прогресс-бар
function seekVideo(e) {
    const rect = progressContainer.getBoundingClientRect();
    const offsetX = e.clientX - rect.left;
    const percent = offsetX / rect.width;
    video.currentTime = percent * video.duration;
}

// Preview времени при наведении на прогресс-бар
function previewTime(e) {
    const rect = progressContainer.getBoundingClientRect();
    const offsetX = e.clientX - rect.left;
    const percent = Math.max(0, Math.min(1, offsetX / rect.width));
    const previewTime = percent * video.duration;
    
    progressPreview.textContent = formatTime(previewTime);
    progressPreview.style.left = `${percent * 100}%`;
}

// Picture-in-Picture
function togglePiP() {
    if (document.pictureInPictureElement) {
        document.exitPictureInPicture();
        pipBtn.textContent = '◫';
    } else {
        video.requestPictureInPicture().then(() => {
            pipBtn.textContent = '❐';
        }).catch(err => {
            console.error('Ошибка PiP:', err);
        });
    }
}

// Полноэкранный режим
function toggleFullscreen() {
    const player = document.querySelector('.video-player');
    
    if (!document.fullscreenElement) {
        player.requestFullscreen().then(() => {
            fullscreenBtn.textContent = '❐';
        }).catch(err => {
            console.error('Ошибка полноэкранного режима:', err);
        });
    } else {
        document.exitFullscreen().then(() => {
            fullscreenBtn.textContent = '⛶';
        });
    }
}

// Инициализация событий
playBtn.addEventListener('click', togglePlay);
playLarge.addEventListener('click', togglePlay);
volumeSlider.addEventListener('input', setVolume);
speedSelect.addEventListener('change', setSpeed);
qualitySelect.addEventListener('change', setQuality);
pipBtn.addEventListener('click', togglePiP);
fullscreenBtn.addEventListener('click', toggleFullscreen);

// Прогресс-бар события
progressContainer.addEventListener('click', seekVideo);
progressContainer.addEventListener('mousemove', previewTime);
progressContainer.addEventListener('mouseenter', () => {
    progressPreview.style.opacity = '1';
});
progressContainer.addEventListener('mouseleave', () => {
    progressPreview.style.opacity = '0';
});

// Скрытие оверлея при воспроизведении
video.addEventListener('play', () => {
    isPlaying = true;
    playBtn.textContent = '⏸';
    playLarge.textContent = '⏸';
    videoOverlay.style.opacity = '0';
});

video.addEventListener('pause', () => {
    isPlaying = false;
    playBtn.textContent = '▶';
    playLarge.textContent = '▶';
    videoOverlay.style.opacity = '1';
});

video.addEventListener('ended', () => {
    isPlaying = false;
    playBtn.textContent = '▶';
    playLarge.textContent = '▶';
    video.style.filter = 'blur(0px)';
    motionBlurOverlay.style.opacity = '0';
    speedIndicator.classList.remove('show');
    videoOverlay.style.opacity = '1';
});

video.addEventListener('timeupdate', updateTime);
video.addEventListener('loadedmetadata', updateTime);

// Автоматическое скрытие оверлея через 3 секунды
let overlayTimeout;
video.addEventListener('play', () => {
    clearTimeout(overlayTimeout);
    videoOverlay.style.opacity = '0';
});

video.addEventListener('pause', () => {
    clearTimeout(overlayTimeout);
    overlayTimeout = setTimeout(() => {
        if (!isPlaying) {
            videoOverlay.style.opacity = '1';
        }
    }, 3000);
});

video.addEventListener('mouseenter', () => {
    clearTimeout(overlayTimeout);
});

video.addEventListener('mouseleave', () => {
    if (!isPlaying) {
        overlayTimeout = setTimeout(() => {
            videoOverlay.style.opacity = '1';
        }, 3000);
    }
});

// Загрузка видео
video.load();

// Обработка изменения скорости
video.addEventListener('ratechange', () => {
    const currentRate = video.playbackRate;
    if (currentRate !== 1) {
        speedIndicator.textContent = currentRate + 'x';
        speedIndicator.classList.add('show');
    }
});

// Обработка полноэкранного режима
document.addEventListener('fullscreenchange', () => {
    if (!document.fullscreenElement) {
        fullscreenBtn.textContent = '⛶';
    }
});

// Обработка клавиш
document.addEventListener('keydown', (e) => {
    if (e.code === 'Space' || e.code === 'k') {
        e.preventDefault();
        togglePlay();
    } else if (e.code === 'ArrowRight') {
        video.currentTime += 5;
    } else if (e.code === 'ArrowLeft') {
        video.currentTime -= 5;
    } else if (e.code === 'ArrowUp') {
        video.volume = Math.min(1, video.volume + 0.1);
        volumeSlider.value = video.volume;
    } else if (e.code === 'ArrowDown') {
        video.volume = Math.max(0, video.volume - 0.1);
        volumeSlider.value = video.volume;
    } else if (e.code === 'f') {
        toggleFullscreen();
    } else if (e.code === 'p') {
        togglePiP();
    }
});

// Скрытие курсора при бездействии в полноэкранном режиме
let cursorTimeout;
video.addEventListener('mousemove', () => {
    document.body.style.cursor = 'default';
    clearTimeout(cursorTimeout);
    
    cursorTimeout = setTimeout(() => {
        if (document.fullscreenElement) {
            document.body.style.cursor = 'none';
        }
    }, 3000);
});