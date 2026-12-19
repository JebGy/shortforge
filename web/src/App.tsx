import { MotionConfig } from 'motion/react';
import { Navbar } from './components/Navbar';
import { Hero } from './components/Hero';
import { StackStrip } from './components/StackStrip';
import { ProblemSection } from './components/ProblemSection';
import { PipelineSection } from './components/PipelineSection';
import { CapabilitiesBento } from './components/CapabilitiesBento';
import { SpecWorkbench } from './components/SpecWorkbench';
import { GallerySection } from './components/GallerySection';
import { RoadmapFooter } from './components/RoadmapFooter';

export function App() {
  return (
    <MotionConfig reducedMotion="user">
      <div className="min-h-[100dvh] bg-canvas-light text-ink-light dark:bg-canvas-dark dark:text-ink-dark">
        <Navbar />
        <main>
          <Hero />
          <StackStrip />
          <ProblemSection />
          <PipelineSection />
          <CapabilitiesBento />
          <SpecWorkbench />
          <GallerySection />
          <RoadmapFooter />
        </main>
      </div>
    </MotionConfig>
  );
}

export default App;
