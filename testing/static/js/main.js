(function ($) {
    "use strict";

    // Spinner
    var spinner = function () {
        setTimeout(function () {
            if ($('#spinner').length > 0) {
                $('#spinner').removeClass('show');
            }
        }, 1);
    };
    spinner();


    // Initiate the wowjs
    new WOW().init();


    // Sticky Navbar
    $(window).scroll(function () {
        if ($(this).scrollTop() > 45) {
            $('.navbar').addClass('sticky-top shadow-sm');
        } else {
            $('.navbar').removeClass('sticky-top shadow-sm');
        }
    });


    // Dropdown on mouse hover
    const $dropdown = $(".dropdown");
    const $dropdownToggle = $(".dropdown-toggle");
    const $dropdownMenu = $(".dropdown-menu");
    const showClass = "show";

    $(window).on("load resize", function () {
        if (this.matchMedia("(min-width: 992px)").matches) {
            $dropdown.hover(
                function () {
                    const $this = $(this);
                    $this.addClass(showClass);
                    $this.find($dropdownToggle).attr("aria-expanded", "true");
                    $this.find($dropdownMenu).addClass(showClass);
                },
                function () {
                    const $this = $(this);
                    $this.removeClass(showClass);
                    $this.find($dropdownToggle).attr("aria-expanded", "false");
                    $this.find($dropdownMenu).removeClass(showClass);
                }
            );
        } else {
            $dropdown.off("mouseenter mouseleave");
        }
    });


    // Back to top button
    $(window).scroll(function () {
        if ($(this).scrollTop() > 300) {
            $('.back-to-top').fadeIn('slow');
        } else {
            $('.back-to-top').fadeOut('slow');
        }
    });
    $('.back-to-top').click(function () {
        $('html, body').animate({ scrollTop: 0 }, 1500, 'easeInOutExpo');
        return false;
    });


    // Facts counter
    $('[data-toggle="counter-up"]').counterUp({
        delay: 10,
        time: 2000
    });


    // Modal Video
    $(document).ready(function () {
        var $videoSrc;
        $('.btn-play').click(function () {
            $videoSrc = $(this).data("src");
        });
        console.log($videoSrc);

        $('#videoModal').on('shown.bs.modal', function (e) {
            $("#video").attr('src', $videoSrc + "?autoplay=1&amp;modestbranding=1&amp;showinfo=0");
        })

        $('#videoModal').on('hide.bs.modal', function (e) {
            $("#video").attr('src', $videoSrc);
        })
    });


    // Testimonials carousel
    $(".testimonial-carousel").owlCarousel({
        autoplay: true,
        smartSpeed: 1000,
        center: true,
        margin: 24,
        dots: true,
        loop: true,
        nav: false,
        responsive: {
            0: {
                items: 1
            },
            768: {
                items: 2
            },
            992: {
                items: 3
            }
        }
    });


    var breakfast = $("#tab-1").children().children()
    var Launch = $("#tab-2").children()
    var Dinner = $("#tab-3").children()
    var list = []

    for (let i = 0; i < breakfast.length; i++) {
        let element = $(breakfast[i]);

        if (!element.hasClass("breakfast")) {
            list.push(element)
            element.remove()
        }
    }
    for (const itme in list) {
        var element = $(list[itme])
        if (element.hasClass("launch")) {
            Launch.append(element)
        } else {
            Dinner.append(element)
        }
    }

    var i = $("#img")
    i.width(screen.width / 1.4)

    $(".nav.nav-pills.nav-justified").click((e) => {
        // nav itme status
        $("a.active").removeClass("active")
        $(e.target).addClass("active")
        var active = $(e.target)
        //tab-content state

        var div_featured = $("#featured")
        var div_popular = $("#popular")
        var div_latest = $("#latest")
        
        var div_all = $(".container.tab-pane")
        for (let index = 0; index < div_all.length; index++) {
            const element = div_all[index];

            $(element).removeClass("active")
            $(element).addClass("fade")
        }
        if (active.attr("data-toggle") == "featured") {
            div_featured.addClass("active")
            div_featured.removeClass("fade")

        }
        else if (active.attr("data-toggle") == "popular") {
            div_popular.addClass("active")
            div_popular.removeClass("fade")

        }
        else if (active.attr("data-toggle") == "latest") {
            div_latest.addClass("active")
            div_latest.removeClass("fade")

        }
    })

})(jQuery);
//#region booking
function submitForm(event) {
    event.preventDefault()
    var taget = event.target
    var dateTime = $(taget[3]).val()

    var token = taget[0].value
    //#region if
    if (dateTime.split(" ")[2]) {
        if (dateTime.split(" ")[2].toLowerCase() === "pm") {
            var min = dateTime.split(" ")[1].split(":")[1]
            var hour = dateTime.split(" ")[1].split(":")[0]

            hour = parseInt(hour) + 12
            if (hour >= 24){
                hour="00"
            }
            var clock = `${hour}:${min}`
            $(taget[3]).val(`${dateTime.split(" ")[0]} ${clock}`)
        }
        else {
            $(taget[3]).val(dateTime.replace("AM", ""))
        }
    }

    //#endregion if
    const url = `${window.location.protocol}//${window.location.host}/booking/`
    //#region form Data
    var data = new FormData(taget)
    data.append("Name", $(taget[1]).val())
    data.append("Email", $(taget[2]).val())
    data.append("DateTime", $(taget[3]).val())
    data.append("Number", $(taget[4]).val())
    data.append("Other", $(taget[5]).val())
    console.log($(taget[5]).val())
    //#endregion form Data

    fetch(url, {
        method: 'POST',
        headers: {
            'X-CSRFToken': token,
        },
        body: data
    }).then((response) => {
        if (response.status == 200) {
            console.log("created")
            //#region Empty Filds
            $(taget[1]).val("")
            $(taget[3]).val("")
            $(taget[2]).val("")
            $(taget[4]).val("")
            $(taget[5]).val("")
            //#endregion Empty Filds
        }
    })
}
//#endregion booking

$(document.querySelectorAll("#reply")).click((e)=>{
    let target=e.target
    console.log($(target).parent().children()[2])
    $("#selected").show()
    $("#selected").children("p").html(`  در حال پاسخ به  :${$(target).parent().children()[0].innerHTML} - ${$(target).parent().children()[2].innerHTML}`)
    $("#reply_form").val(Number($(target).attr("data-toggle")))
})