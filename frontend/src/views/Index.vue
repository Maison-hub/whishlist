<script setup>
import { ref, onMounted, onBeforeUnmount } from 'vue';
import Rating from 'primevue/rating';
import { createSnow, showSnow, destroySnow } from '../utils/pure-snow.js';
import AuthLayout from '../layouts/AuthLayout.vue';
import NavBar from '../components/ui/NavBar.vue';
import { useRouter } from 'vue-router';

const router = useRouter();
const value = ref(5)

onMounted(() => {
  // exécuter seulement côté client
  if (typeof window !== 'undefined') {
    createSnow()      // génère les flakes / CSS
    showSnow(true)    // affiche
  }
})

onBeforeUnmount(() => {
    if (typeof window !== 'undefined') {
        showSnow(false)
        destroySnow()
    }
})

</script>

<template>
    <NavBar />
        <div class="h-screen w-screen absolute" id="snow"></div>
        <div class="w-full flex items-center justify-center pt-8 p-2">
            <div class="bg-linear-to-b from-transparent to-primary-500/20 border border-primary-500 rounded-full py-1 px-2 text-gray-800">
                🎄 Offre spéciale Noël : 50% de réduction sur tous les plans premium !
            </div>
        </div>
        <div class="flex items-center justify-between h-[calc(100vh-120px)] text-balck">
            <div class="flex-1 px-8 h-full flex flex-col justify-start pt-24">
                <h1 class="text-8xl! font-bold bg-linear-to-br text-black">
                    Faites un
                    <span class=" text-transparent bg-linear-to-br from-orange-900 to-orange-500 bg-clip-text">
                      vœu
                    </span>
                    
                    Partagez le
                    <span class=" text-transparent bg-linear-to-br from-orange-900 to-orange-500 bg-clip-text">
                        avec style
                    </span>
                </h1>
                <p class="pt-2 text-xl text-black/80">
                  Créez et partagez vos listes de souhaits avec vos amis et votre famille pour rendre vos occasions spéciales inoubliables.
                </p>
                <div class="pt-4 flex flex-row gap-4">
                  <router-link to="/lists">
                    <Button class="w-fit" label="Créer une liste"/>
                  </router-link>
                  <router-link to="/register">
                    <Button class="w-fit" label="Créer un compte" variant="outlined" />
                  </router-link>
                </div>
                <div class="flex flex-row items-center justify-around w-full h-full text-black">
                    <div class="flex flex-col items-center justify-center">
                        <div class="font-bold text-6xl">500+</div>
                        <div class="text-lg font-semibold">Utilisateurs et familles heureuses</div>
                        <div class="scale-125 w-fit">
                            <Rating v-model="value" readonly :stars="5" />
                        </div>
                    </div>
                    <div class="flex flex-col items-center justify-center">
                        <div class="font-bold text-6xl">1300+</div>
                        <div class="text-lg font-semibold">Cadeaux achetés 🎁</div>
                        <div class=" opacity-0 scale-125 w-fit">
                            <Rating v-model="value" readonly :stars="5" />
                        </div>
                    </div>
                </div>
            </div>
            <div class="flex-1 flex justify-center items-center text-black">
                <div class="phone w-80 h-[600px] border-8 border-surface-700 rounded-4xl bg-surface-100">
                    <div class="notch w-full h-4 flex justify-center items-center rounded-t-lg">
                        <div class="bg-surface-700 h-full w-1/3 rounded-b-lg"></div>
                    </div>
                    <div class="p-4">
                        <h2 class="text-xl font-semibold mb-4">Liste de souhaits d’anniversaire de Karl</h2>
                        <ul class="list flex flex-col gap-3">
                            <li class="rounded-lg p-1.5 bg-surface-200">
                                <div class="flex flex-row items-center gap-4">
                                    <img class="w-12 h-12 rounded-md" src="https://image.son-video.com/images/article/sony/SONYPS5DIGIT/ps5-edition-digitale_64a3ce17261a4_1200.jpg?p=600" alt="Play 5">
                                    <div class="w-full flex justify-between items-center pr-2">
                                        <span class="">PlayStation 5</span>
                                        <div class="bg-black/10 w-4 h-4 rounded-full"></div>
                                    </div>
                                </div>
                            </li>
                            <li class="rounded-lg p-1.5 bg-surface-200 border-2 border-orange-500/50">
                                <div class="flex flex-row items-center gap-4">
                                    <div class="absolute flex flex-row items-end gap-1 -translate-y-10 -translate-x-1/2">
                                        <img class="rounded-full w-8 h-8 border-2 object-cover border-orange-500" src="https://img.freepik.com/free-photo/selfie-portrait-videocall_23-2149186122.jpg?semt=ais_hybrid&w=740&q=80" alt="">
                                        <div class="text-xs text-white bg-orange-500 rounded-t-lg rounded-br-lg px-2 py-1 shadow-lg">
                                            Je lui prend ça, <br/> il en parle tout le temps !
                                        </div>
                                    </div>
                                    <img class="w-12 h-12 rounded-md" src="https://www.cdiscount.com/pdt2/6/8/5/1/700x700/lg8806084070685/rw/lg-tv-oled-4k-106-cm-tv-lg-oled-evo-oled42c3.jpg" alt="Play 5">
                                    <div class="w-full flex justify-between items-center pr-2">
                                        <span class="">Téle Oled</span>
                                        <div class="bg-orange-500 w-4 h-4 rounded-full flex justify-center items-center">
                                            <i class="pi pi-check text-white" style="font-size: 0.5rem"></i>
                                        </div>
                                    </div>
                                </div>
                            </li>
                            <li class="rounded-lg p-1.5 bg-surface-200">
                                <div class="flex flex-row items-center gap-4">
                                    <img class="w-12 h-12 rounded-md" src="https://monpetitmug.com/1037-large_default/mug-world-s-best-boss.jpg" alt="Play 5">
                                    <div class="w-full flex justify-between items-center pr-2">
                                        <span class="">Mug</span>
                                        <div class="bg-black/10 w-4 h-4 rounded-full"></div>
                                    </div>
                                </div>
                            </li>
                            <li class="rounded-lg p-1.5 bg-surface-200 border-2 border-green-500/50">
                                <div class="flex flex-row items-center gap-4">
                                    <div class="absolute flex flex-row items-end gap-1 -translate-y-10 translate-x-1/2">
                                        <div class="text-xs text-white bg-green-500 rounded-t-lg rounded-bl-lg px-2 py-1 shadow-lg">
                                            Ok je m'occupe de celui-là !
                                        </div>
                                        <img class="rounded-full w-8 h-8 border-2 object-cover border-green-500" src="https://plus.unsplash.com/premium_photo-1669879825881-6d4e4bde67d5?fm=jpg&q=60&w=3000&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8NXx8cmFuZG9tJTIwcGVvcGxlfGVufDB8fDB8fHww" alt="">
                                    </div>
                                    <img class="w-12 h-12 rounded-md" src="https://www.espritjeu.com/upload/image/bicycle-standard-p-image-67320-grande.jpg" alt="Play 5">
                                    <div class="w-full flex justify-between items-center pr-2">
                                        <span class="">Jeu de carte Bicycle</span>
                                        <div class="bg-green-500 w-4 h-4 rounded-full flex justify-center items-center">
                                            <i class="pi pi-check text-white" style="font-size: 0.5rem"></i>
                                        </div>  
                                    </div>
                                </div>
                            </li>
                                <li class="rounded-lg p-1.5 bg-surface-200">
                                <div class="flex flex-row items-center gap-4">
                                    <img class="w-12 h-12 rounded-md" src="https://wempe-media.com/media/image/m126234-0051_slide_3_landscape.jpg?id=cef50308700b615db2e7b82438cb76d6" alt="Play 5">
                                    <div class="w-full flex justify-between items-center pr-2">
                                        <span class="">Montre en acier</span>
                                        <div class="bg-black/10 w-4 h-4 rounded-full"></div>
                                    </div>
                                </div>
                            </li>
                        </ul>
                    </div>
                </div>
            </div>
        </div>
</template>

<style scoped>
    .phone{
        transform:
        perspective(1000px)
        rotateX(4deg)
        rotateY(-16deg)
        rotateZ(4deg);
        box-shadow: 0px 0px 80px 10px rgba(0, 0, 0, 0.3);    }

    .list li{
        transform: translateX(-5px);
        box-shadow: 5px 0px 7px 0px rgba(0, 0, 0, 0.1);
    }
</style>