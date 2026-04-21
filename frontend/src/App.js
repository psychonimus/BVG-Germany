import React from "react";
import "@/App.css";
import { BrowserRouter, Routes, Route } from "react-router-dom";
import { Toaster } from "sonner";
import { LangProvider } from "@/context/LangContext";
import Header from "@/components/sections/Header";
import Hero from "@/components/sections/Hero";
import About from "@/components/sections/About";
import Services from "@/components/sections/Services";
import ProcessFlow from "@/components/sections/ProcessFlow";
import Employers from "@/components/sections/Employers";
import Candidates from "@/components/sections/Candidates";
import Platform from "@/components/sections/Platform";
import Contact from "@/components/sections/Contact";
import Footer from "@/components/sections/Footer";

const Home = () => (
  <main data-testid="home-page" className="bg-white text-[#0A1F44]">
    <Header />
    <Hero />
    <About />
    <Services />
    <ProcessFlow />
    <Employers />
    <Candidates />
    <Platform />
    <Contact />
    <Footer />
  </main>
);

function App() {
  return (
    <LangProvider>
      <div className="App">
        <BrowserRouter>
          <Routes>
            <Route path="/" element={<Home />} />
          </Routes>
        </BrowserRouter>
        <Toaster position="top-right" richColors closeButton />
      </div>
    </LangProvider>
  );
}

export default App;
