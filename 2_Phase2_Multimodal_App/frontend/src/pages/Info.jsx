import { Link } from 'react-router-dom';
import Cards from '../components/Cards';
const Sec = ({ t, children }) => <section className="mb-10"><h2>{t}</h2>{children}</section>;
const List = ({ items }) => <ul className="card list-disc pl-10 space-y-1">{items.map(i => <li key={i}>{i}</li>)}</ul>;
export const About = () => <main className="wrap">
  <Sec t="The healthcare problem"><List items={['Imaging data keeps increasing in volume.','Analysing several imaging modalities together is difficult.','Traditional AI predictions are hard to interpret.','Clinicians need understandable clinical evidence.','Reviewing multiple scans over time is difficult.']} /></Sec>
  <Sec t="Vision and mission"><Cards cols="" items={ [['Vision','Make AI-assisted medical imaging more understandable, accessible and useful for clinical professionals.'],['Mission','Develop an integrated decision-support platform combining specialist AI models, explainability techniques and patient-level information.']]} /></Sec>
  <Sec t="What makes BlackboxMD different?"><List items={['Multi-modality imaging analysis','Multiple specialist AI models, one per scan type','Grad-CAM visual evidence','Patient-level scan history and comparison (not model fusion)','Confidence and uncertainty assessment','BioBERT disease entity extraction from optional clinical context']} /></Sec>
  <Sec t="Why explainable AI?"><p className="mb-4">Explanations help a clinician review:</p>
    <List items={['What the image model predicted','Which image regions influenced the model score','Which clinical context mentions were supplied separately','What the model scope and uncertainty limits are']} />
    <p className="mt-3">These explanations describe model behaviour. They do not prove a medical cause.</p></Sec>
  <Sec t="Explainability and clinical NLP"><Cards cols="lg:grid-cols-2" items={[
    ['Grad-CAM',"Heatmaps highlight image regions that influenced an image-model score; they are not lesion segmentation."],
    ['BioBERT disease NER','Extracts disease mentions from optional user-supplied clinical context. Other cues use explicit phrase matching.'],
    ['Controlled explanation engine','Reports model output, Grad-CAM location and context mentions using fixed templates; it does not generate diagnoses.'],
    ['No image/context fusion','Clinical context does not alter CNN probabilities. SHAP and a clinical fusion model are not implemented.']
  ]} /></Sec>
  <Sec t="Clinical decision support"><p className="card font-semibold text-navy">BlackboxMD is designed to support doctors, not replace them. Qualified healthcare professionals should review all predictions, and patient data must be handled securely.</p></Sec>
</main>;
export const Features = () => <main className="wrap">
  <h2>Features</h2>
  <Cards cols="lg:grid-cols-2" items={[
    ['1. Multi-modality imaging','Chest X-ray, chest CT and MRI, with lung ultrasound upload checks in development.'],
    ['2. Specialist image models','Separate models produce their own predictions and probabilities for each supported modality.'],
    ['5. Biomedical NLP','BioBERT disease NER extracts disease mentions from optional clinical context; explicit context cues are extracted separately.'],
    ['7. Evidence-grounded reports','Fixed templates display CNN scores, Grad-CAM metadata and clinical context as separate evidence streams.']
  ]} />
  <div className="grid gap-4 md:grid-cols-2 mt-4">
    <div className="card"><h3>3. Grad-CAM explanations</h3><div className="relative my-3"><img src="xray.jpg" alt="Sample X-ray" className="w-full rounded-xl" /><span className="absolute left-[60%] top-[30%] w-1/4 aspect-square rounded-full blur-md bg-orange-400/60" /></div><p>Illustration only. A Grad-CAM hotspot is not a lesion detector or measured lesion location.</p></div>
    <div className="card"><h3>4. Patient-level scan history</h3><div className="text-center font-semibold text-navy my-3 space-y-2"><div className="flex gap-2"><span className="flex-1 bg-sky rounded-lg p-3">Earlier scan</span><span className="flex-1 bg-sky rounded-lg p-3">Latest scan</span></div><div>↓</div><div className="border-2 border-teal rounded-lg p-3">Chronological comparison</div></div><p>Scans are compared by modality and date. No combined prediction or image/context fusion model is implemented.</p></div>
  </div>
</main>;
const STEPS = [
  ['Scan upload','The user uploads one or two scans and may enter optional pseudonymised clinical context.'],
  ['AI modality routing','The backend selects the specialist image model for each scan.'],
  ['Specialist model analysis','Each image model produces its own structured prediction and probability scores.'],
  ['Visual explanation','Grad-CAM records image regions that influenced the selected CNN score; it does not detect or measure a lesion.'],
  ['Biomedical NLP','BioBERT disease NER extracts disease mentions from optional context; deterministic patterns capture selected context cues.'],
  ['Evidence-grounded explanation','Fixed templates display CNN output, Grad-CAM metadata and context mentions as separate evidence streams. Context does not change CNN scores.'],
  ['Patient-level report','The report compares scan history and modalities but does not fuse them into a combined prediction.'],
  ['Doctor review','A qualified clinician checks the original scans, context and limitations before making decisions.']
];
export const How = () => <main className="wrap">
  <h2>System architecture and workflow</h2>
  <ol className="max-w-2xl mx-auto">{STEPS.map(([t,d],i) => <li key={t}>{i>0 && <div className="text-center text-teal text-2xl" aria-hidden>↓</div>}<div className="card"><h3>{i+1}. {t}</h3><p>{d}</p></div></li>)}</ol>
  <h2 className="mt-10">Guidelines for using the platform</h2>
  <List items={['Use supported medical imaging files that are clear and readable.','Use pseudonymous patient identifiers and do not enter direct identifiers in clinical context.','Upload a second scan only if it is from the same patient.','Review the original scan alongside Grad-CAM.','Interpret confidence scores carefully; they do not guarantee correctness.','Refer uncertain results for professional review.','Never treat AI output as a final diagnosis.']} />
  <Link to="/start" className="btn mt-6">Get started</Link>
</main>;
