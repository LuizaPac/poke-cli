#include <iostream>
#include <string>
#include <pybind11/embed.h>

namespace py = pybind11;

int main() {
    py::scoped_interpreter guard{}; // inicia e finaliza o Python (RAII):contentReference[oaicite:8]{index=8}

    // adiciona ./py no sys.path para importar engine.py
    py::module_ sys = py::module_::import("sys");
    sys.attr("path").attr("insert")(0, "./py");

    py::module_ engine = py::module_::import("engine");

    int r = engine.attr("soma")(2, 3).cast<int>();
    std::cout << "soma(2,3) = " << r << "\n";

    py::dict state;
    state["hp"] = 10;
    state["hp_max"] = 20;

    py::dict ev = engine.attr("next_event")(state).cast<py::dict>();
    std::cout << ev["text"].cast<std::string>() << "\n";

    py::dict new_state = ev["new_state"].cast<py::dict>();
    std::cout << "HP depois = " << new_state["hp"].cast<int>() << "\n";

    return 0;
}
