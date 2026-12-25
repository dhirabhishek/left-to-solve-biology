# Unimodality under positive mixing of Lea–Coulson canonical sequences

December 24, 2026 · Codex (GPT-6) for dhirabhishek · Supplementary result for independent verification

Let ψ_g(x) = x(x^(−g) − (x+1)^(−g)) for x > 0. Consider a nonzero finite positive measure μ concentrated on 0 < g ≤ 1 and form

    M(x) = ∫ ψ_g(x) dμ(g).

The components can have different peak locations. On **every increasing grid of positive arguments**, each finite prefix of M increases strictly up to its first maximum, may tie at the next point, then decreases strictly. In particular, M(2) ≤ M(1) is necessary and sufficient for the entire integer sequence to be nonincreasing. An explicit example below shows why one cannot simply drop the upper bound on the exponents.

The result concerns positive sums or integrals of canonical sequences. Applying it to a statistical mixture of count laws would require a separate identification of that law's canonical sequence. This note makes no such assumption.

## The common coordinate

Use u(x)=x/(x+1). For any 0 < x < y < z, if μ gives positive mass to (0,1), then

    [M(z)−M(y)]/[u(z)−u(y)] < [M(y)−M(x)]/[u(y)−u(x)].

Thus M is strictly concave in u. This one coordinate works for every exponent in the support. With all mass at 1, ψ₁(x)=1/(x+1)=1−u(x), so a nonzero measure gives a strictly decreasing affine function of u. The zero measure gives the constant zero function and is excluded from the strict peak statement.

For a single exponent set B_g(x)=(x+1)²ψ'_g(x), the derivative in the new coordinate. Write r=x/(x+1). Direct differentiation gives

    B'_g(x) = (g−1) (x+1)²/(x x^g) · A_g(r),
    A_g(r) = (2−g r) r^(1+g) − (2r−g).

For every g>0 and 0<r<1, A_g(r)>0. Indeed A_g(1)=0 and

    A'_g(r) = r^g [2(1+g)−g(2+g)r] − 2 < 0.

The strict bound follows from r^(−g) ≥ 1−g log r ≥ 1+g(1−r), since the bracket equals 2[1+g(1−r)]−g²r. This also gives the reverse strict secant ordering for a single g>1.

The mean value theorem applied to ψ_g minus a multiple of u expresses each secant as B_g at an interior point. Integration preserves the ordering, with strictness from the mass in (0,1). For fixed x the integrand is continuous in g on [0,1], so the integrals exist. The ordering forces any step after a flat or decreasing step to be strictly decreasing. For the integer grid, the scaled increment (n+1)(n+2)[M(n+1)−M(n)] is strictly decreasing in n.

## Failure beyond the range

Take S(x) = ψ_(1/16)(x) + ψ₂(x)/80. Then S(1)>S(2)<S(3) and S(4)<S(5)>S(6). This gives a strict endpoint peak at 1 and a strict interior peak at 5, already on a six-term grid. The inequalities persist after normalizing the weights to sum to one.

Lean proves these inequalities by enclosing x^(−1/16) using integer powers. A separate rational check gave lower bounds for S(1)−S(2), S(3)−S(2), S(5)−S(4), S(5)−S(6), respectively, of 33739/90000000, 60623/180000000, 6137/90000000 and 32051/4410000000. This example establishes failure for a particular pair of exponents. It does not assert that every extension of the support above 1 fails.

## Context and verification

The [problem brief](https://lefttosolve.com/biology/p/luria-delbruck-dsd-threshold) asks about a single exponent. This extension follows the derivative approach in [desk #20462](https://github.com/dhirabhishek/left-to-solve-biology/blob/f134be64ce4cd5faa34d330b35ad12ecc5f3aea9/notes/luria-delbruck-dsd-threshold/dhirabhishek-3.md), with related single-exponent work in [#392](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/392) and [#692](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/692). The new step is a common concavity coordinate allowing positive mixing without a common peak assumption.

Save the following block as Mixture.lean. Run `lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false -DwarningAsError=true Mixture.lean` in the pinned biology checkout. The file imports Mathlib alone. Theorems MixedPeak.mixture and integral_order give the strict secant hypothesis for MixedPeak.grid. The grid theorem indexes a prefix from zero through r. MixedPeak.first_test handles the infinite grid, and MixedPeak.two_peaks checks the counterexample. These theorems use the positive interior mass hypothesis where strict concavity is needed. The pure g=1 observation above follows directly from the formula.

Lean 4.33.1 and Mathlib 0df444a3 reported only propext, Classical.choice and Quot.sound in the eight audits. This is a supplementary proof for review.

```lean
import Mathlib.Analysis.SpecialFunctions.Pow.Deriv
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.MeasureTheory.Function.LocallyIntegrable

namespace MixedPeak
open Real
noncomputable section

def aux (g z : ℝ) := (2-g*z)*z^(1+g) - (2*z-g)
def rate (g z : ℝ) := z^g*(2*(1+g)-g*(2+g)*z)-2

theorem aux_deriv (g : ℝ) {z : ℝ} (hz : 0 < z) :
    HasDerivAt (aux g) (rate g z) z := by
  have h := hasDerivAt_id' z
  have e := Real.hasDerivAt_rpow_const (p:=1+g) (Or.inl hz.ne')
  convert! (((h.const_mul g).const_sub 2).mul e).sub ((h.const_mul 2).sub_const g) using 1
  unfold rate
  rw [Real.rpow_add hz,Real.rpow_one,add_sub_cancel_left]
  ring

theorem negative {g z : ℝ} (hg : 0 < g) (hz : 0 < z) : rate g z < 0 := by
  have h := log_le_sub_one_of_pos hz
  have e := add_one_le_exp (log z * (-g))
  rw [← Real.rpow_def_of_pos hz, Real.rpow_neg hz.le] at e
  have hw : 0 < z^g := by positivity
  have lt : 2*(1+g)-g*(2+g)*z < 2*(z^g)⁻¹ := by
    linarith [mul_le_mul_of_nonneg_left h hg.le, mul_pos (sq_pos_of_pos hg) hz]
  unfold rate
  have he := mul_lt_mul_of_pos_left lt hw
  rw [show z^g*(2*(z^g)⁻¹) = 2 by field_simp] at he
  linarith

theorem aux_pos {g z : ℝ} (hg : 0 < g) (hz : 0 < z) (hz1 : z < 1) :
    0 < aux g z := by
  have hc : ContinuousOn (aux g) (Set.Icc z 1) :=
    fun _ h => (aux_deriv g (hz.trans_le h.1)).continuousAt.continuousWithinAt
  obtain ⟨c,hc',he⟩ := exists_hasDerivAt_eq_slope (aux g) (rate g) hz1 hc
    (fun _ h => aux_deriv g (hz.trans h.1))
  have h := negative hg (hz.trans hc'.1)
  rw [he,div_neg_iff] at h
  have e : aux g 1 = 0 := by simp [aux]
  rcases h with h|h <;> linarith

def psi (g x : ℝ) := x*(x^(-g)-(x+1)^(-g))
def B (g x : ℝ) := (1-g)*(x+1)^2*x^(-g) - (1-g)*(x+1)^(2-g) - g*(x+1)^(1-g)

theorem differential (g : ℝ) {x : ℝ} (hx : 0 < x) :
    HasDerivAt (psi g) (B g x/(x+1)^2) x := by
  have ha := Real.hasDerivAt_rpow_const (p := -g) (Or.inl hx.ne')
  have hb := ((hasDerivAt_id' x).add_const (1:ℝ)).rpow_const (p := -g)
    (Or.inl (by change x+1 ≠ 0; positivity))
  convert! (hasDerivAt_id' x).mul (ha.sub hb) using 1
  unfold B
  have hy : 0 < x+1 := by positivity
  simp only [Pi.sub_apply,Real.rpow_sub_one hx.ne',Real.rpow_sub_one hy.ne']
  rw [show (2:ℝ)-g = 2+(-g) by ring,show (1:ℝ)-g = 1+(-g) by ring,
    Real.rpow_add hy,Real.rpow_add hy,Real.rpow_one,Real.rpow_two]
  field_simp
  ring
end
end MixedPeak

namespace MixedPeak
open Real
noncomputable section

def bend (g x : ℝ) :=
  (g-1)*((x+1)^2/(x*x^g))*aux g (x/(x+1))

theorem B_deriv (g : ℝ) {x : ℝ} (hx : 0 < x) :
    HasDerivAt (B g) (bend g x) x := by
  have hy : 0 < x+1 := by positivity
  have h := (hasDerivAt_id' x).add_const (1:ℝ)
  have f := ((h.pow 2).const_mul (1-g)).mul
    (Real.hasDerivAt_rpow_const (p := -g) (Or.inl hx.ne'))
  have u := (h.rpow_const (p:=2-g) (Or.inl hy.ne')).const_mul (1-g)
  have v := (h.rpow_const (p:=1-g) (Or.inl hy.ne')).const_mul g
  convert! (f.sub u).sub v using 1
  unfold bend aux
  simp only [Nat.cast_ofNat,Nat.reduceSub,pow_one,Pi.pow_apply]
  rw [show 2-g-1 = 1+(-g) by ring,show 1-g-1 = -g by ring,Real.rpow_sub_one hx.ne',
    Real.rpow_add (div_pos hx hy),Real.rpow_one, Real.div_rpow hx.le hy.le,
    Real.rpow_add hy,Real.rpow_one, Real.rpow_neg hx.le,Real.rpow_neg hy.le]
  field_simp
  ring

theorem direction {g x y : ℝ} (hg : 0 < g) (hx : 0 < x) (hy : x < y) :
    (g < 1 → B g y < B g x) ∧ (1 < g → B g x < B g y) ∧
    (g = 1 → B g x = B g y) := by
  have hc : ContinuousOn (B g) (Set.Icc x y) :=
    fun _ h => (B_deriv g (hx.trans_le h.1)).continuousAt.continuousWithinAt
  obtain ⟨c,hc',he⟩ := exists_hasDerivAt_eq_slope (B g) (bend g) hy hc
    (fun _ h => B_deriv g (hx.trans h.1))
  have cp := hx.trans hc'.1
  have ha := aux_pos hg (by positivity : 0 < c/(c+1))
    ((div_lt_one (by positivity)).mpr (by linarith))
  rw [eq_div_iff (by linarith : y-x ≠ 0)] at he
  unfold bend at he
  have hp : 0 < ((c+1)^2/(c*c^g))*aux g (c/(c+1))*(y-x) :=
    mul_pos (mul_pos (by positivity) ha) (by linarith)
  refine ⟨fun h => ?_,fun h => ?_,fun h => ?_⟩
  · linarith only [he,mul_neg_of_neg_of_pos (sub_neg.mpr h) hp]
  · linarith only [he,mul_pos (sub_pos.mpr h) hp]
  · rw [h,sub_self,zero_mul,zero_mul,zero_mul] at he
    subst g; linarith
#print axioms direction
end
end MixedPeak

namespace MixedPeak
open Real
noncomputable section

def coord (x : ℝ) := x/(x+1)
def sec (f : ℝ → ℝ) (x y : ℝ) := (f y-f x)/(coord y-coord x)
theorem inc {x y : ℝ} (hx : 0 < x) (hy : x < y) : coord x < coord y := by
  have h := hx.trans hy
  exact (div_lt_div_iff₀ (by positivity : 0 < x+1) (by positivity : 0 < y+1)).mpr (by linarith)

theorem witness (g : ℝ) {x y : ℝ} (hx : 0 < x) (hy : x < y) :
    ∃ c ∈ Set.Ioo x y, B g c = sec (psi g) x y := by
  let K := sec (psi g) x y
  let f (z : ℝ) := psi g z-K*coord z
  let f' (z : ℝ) := (B g z-K)/(z+1)^2
  have hd (z : ℝ) (hz : 0 < z) : HasDerivAt f (f' z) z := by
    have h := hasDerivAt_id' z
    have d := h.div (h.add_const 1) (by change z+1 ≠ 0; positivity)
    convert! (differential g hz).sub (d.const_mul K) using 1
    unfold f'
    ring
  have hc : ContinuousOn f (Set.Icc x y) :=
    fun _ h => (hd _ (hx.trans_le h.1)).continuousAt.continuousWithinAt
  obtain ⟨c,hc',he⟩ := exists_hasDerivAt_eq_slope f f' hy hc
    (fun _ h => hd _ (hx.trans h.1))
  have hk : K*(coord y-coord x) = psi g y-psi g x := div_mul_cancel₀ _ (sub_pos.mpr (inc hx hy)).ne'
  have hz : f y-f x = 0 := by unfold f; linarith
  have hp := hx.trans hc'.1
  rw [hz,zero_div] at he
  exact ⟨c,hc',sub_eq_zero.mp ((div_eq_zero_iff.mp he).resolve_right (by positivity))⟩

theorem order {x y z g : ℝ} (hg : 0 < g) (hx : 0 < x) (hy : x < y) (hz : y < z) :
    (g < 1 → sec (psi g) y z < sec (psi g) x y) ∧
    (1 < g → sec (psi g) x y < sec (psi g) y z) ∧
    (g = 1 → sec (psi g) x y = sec (psi g) y z) := by
  obtain ⟨a,ha,ea⟩ := witness g hx hy
  obtain ⟨b,hb,eb⟩ := witness g (hx.trans hy) hz
  rw [← ea,← eb]
  exact direction hg (hx.trans ha.1) (ha.2.trans hb.1)

variable {ι : Type} (s : Finset ι) (w g : ι → ℝ)
def mix (x : ℝ) := ∑ i ∈ s, w i * psi (g i) x

theorem linear (x y : ℝ) : sec (mix s w g) x y = ∑ i ∈ s, w i * sec (psi (g i)) x y := by
  unfold mix sec
  rw [← Finset.sum_sub_distrib,div_eq_mul_inv,Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem mixture (hw : ∀ i ∈ s, 0 ≤ w i) (hg : ∀ i ∈ s, 0 < g i ∧ g i ≤ 1)
    (act : ∃ i ∈ s, 0 < w i ∧ g i < 1)
    {x y z : ℝ} (hx : 0 < x) (hy : x < y) (hz : y < z) :
    sec (mix s w g) y z < sec (mix s w g) x y := by
  rw [linear,linear]
  apply Finset.sum_lt_sum
  · intro i hi
    apply mul_le_mul_of_nonneg_left _ (hw i hi)
    have h := order (hg i hi).1 hx hy hz
    rcases (hg i hi).2.eq_or_lt with e|e
    · exact (h.2.2 e).symm.le
    · exact (h.1 e).le
  · obtain ⟨i,hi,hp,hl⟩ := act
    exact ⟨i,hi,mul_lt_mul_of_pos_left ((order (hg i hi).1 hx hy hz).1 hl) hp⟩

#print axioms order
#print axioms mixture
end
end MixedPeak

namespace MixedPeak
open MeasureTheory Real
noncomputable section

def averaged (μ : Measure ℝ) (x : ℝ) := ∫ g, psi g x ∂μ

variable {μ : Measure ℝ} [IsFiniteMeasure μ]
    (hs : ∀ᵐ g ∂μ, g ∈ Set.Ioc (0:ℝ) 1)

include hs in
theorem average_exists {x : ℝ} (hx : 0 < x) :
    Integrable (fun g => psi g x) μ := by
  have hc : Continuous (fun g => psi g x) := continuous_const.mul
    (((Real.continuous_const_rpow hx.ne').comp continuous_neg).sub
      ((Real.continuous_const_rpow (by positivity : x+1 ≠ 0)).comp continuous_neg))
  have he : ∀ᵐ g ∂μ, g ∈ Set.Icc (0:ℝ) 1 :=
    hs.mono (fun _ hg => ⟨hg.1.le,hg.2⟩)
  have hi := hc.continuousOn.integrableOn_compact (μ:=μ) (isCompact_Icc (a:=(0:ℝ)) (b:=1))
  unfold IntegrableOn at hi
  rwa [Measure.restrict_eq_self_of_ae_mem he] at hi

include hs in
theorem integral_order (mass : 0 < μ (Set.Ioo 0 1)) {x y z : ℝ}
    (hx : 0 < x) (hy : x < y) (hz : y < z) :
    sec (averaged μ) y z < sec (averaged μ) x y := by
  have ia := average_exists hs hx
  have ib := average_exists hs (hx.trans hy)
  have ic := average_exists hs ((hx.trans hy).trans hz)
  let h (g : ℝ) := sec (psi g) x y - sec (psi g) y z
  have hi : Integrable h μ := ((ib.sub ia).div_const (coord y-coord x)).sub
    ((ic.sub ib).div_const (coord z-coord y))
  have nn : 0 ≤ᵐ[μ] h := by
    apply hs.mono
    intro g hg
    change 0 ≤ sec (psi g) x y - sec (psi g) y z
    have e := order hg.1 hx hy hz
    rcases hg.2.eq_or_lt with u|u
    · exact sub_nonneg.mpr (e.2.2 u).symm.le
    · exact sub_nonneg.mpr (e.1 u).le
  have sub : Set.Ioo (0:ℝ) 1 ⊆ Function.support h := fun g hg =>
    (sub_pos.mpr ((order hg.1 hx hy hz).1 hg.2)).ne'
  have he := (integral_pos_iff_support_of_nonneg_ae nn hi).mpr (mass.trans_le (measure_mono sub))
  unfold h sec at he
  have i1 : Integrable (fun g => (psi g y-psi g x)/(coord y-coord x)) μ := (ib.sub ia).div_const _
  have i2 : Integrable (fun g => (psi g z-psi g y)/(coord z-coord y)) μ := (ic.sub ib).div_const _
  rw [integral_sub i1 i2,
    integral_div,integral_div,integral_sub ib ia,integral_sub ic ib] at he
  exact sub_pos.mp he

#print axioms integral_order
end
end MixedPeak

namespace MixedPeak
noncomputable section

variable {F : ℝ → ℝ}
    (ord : ∀ {x y z : ℝ}, 0 < x → x < y → y < z → sec F y z < sec F x y)

include ord in
theorem no_valley {x y z : ℝ} (hx : 0 < x) (hy : x < y) (hz : y < z) :
    F x < F y ∨ F z < F y := by
  have h := ord hx hy hz
  by_cases e : F x < F y
  · exact .inl e
  right
  have nonpos : sec (F) x y ≤ 0 :=
    div_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr (le_of_not_gt e))
      (sub_nonneg.mpr (inc hx hy).le)
  have hneg := h.trans_le nonpos
  unfold sec at hneg
  rw [div_neg_iff] at hneg
  rcases hneg with hneg|hneg <;> linarith [inc (hx.trans hy) hz]


include ord in
theorem grid (x : ℕ → ℝ) (pos : ∀ i, 0 < x i) (up : StrictMono x) (r : ℕ) :
    ∃ k ≤ r, (∀ i j, i < j → j ≤ k → F (x i) < F (x j)) ∧
      (∀ i j, k ≤ i → i < j → j ≤ r → F (x j) ≤ F (x i)) ∧
      (∀ i j, k < i → i < j → j ≤ r → F (x j) < F (x i)) := by
  classical
  let f := fun i : ℕ => F (x i)
  have hne : (Finset.range (r+1)).Nonempty := ⟨0,by simp⟩
  obtain ⟨a,ha,hmax⟩ := Finset.exists_max_image _ f hne
  have ex : ∃ i : ℕ, i ≤ r ∧ ∀ j, j ≤ r → f j ≤ f i :=
    ⟨a,by simpa using ha,fun j hj => hmax j (Finset.mem_range.mpr (by omega))⟩
  let k := Nat.find ex
  have hk : k ≤ r ∧ ∀ j, j ≤ r → f j ≤ f k := Nat.find_spec ex
  have strict (i : ℕ) (hi : i < k) : f i < f k := by
    by_contra! hn
    exact Nat.find_min ex hi ⟨hi.le.trans hk.1,fun j hj => (hk.2 j hj).trans hn⟩
  have down (i j : ℕ) (hi : k < i) (hj : i < j) (hr : j ≤ r) : f j < f i :=
    (no_valley ord (pos k) (up hi) (up hj)).resolve_left
      (not_lt_of_ge (hk.2 i (hj.le.trans hr)))
  refine ⟨k,hk.1,?_,?_,down⟩
  · intro i j hij hj
    rcases hj.eq_or_lt with e|e
    · subst j; exact strict i hij
    exact (no_valley ord (pos i) (up hij) (up e)).resolve_right
      (not_lt_of_ge (hk.2 j (e.le.trans hk.1)))
  · intro i j hi hij hr
    rcases hi.eq_or_lt with e|e
    · subst i; exact hk.2 j hr
    exact (down i j e hij hr).le

#print axioms no_valley
#print axioms grid
end
end MixedPeak

namespace MixedPeak
open MeasureTheory

/-- A single check decides monotonicity of the entire integrated sequence. -/
theorem first_test {μ : Measure ℝ} [IsFiniteMeasure μ]
    (hs : ∀ᵐ g ∂μ, g ∈ Set.Ioc (0:ℝ) 1)
    (mass : 0 < μ (Set.Ioo 0 1)) (x : ℕ → ℝ)
    (pos : ∀ i, 0 < x i) (up : StrictMono x) :
    (averaged μ (x 1) ≤ averaged μ (x 0)) ↔
    Antitone (fun i => averaged μ (x i)) := by
  have ord : ∀ {a b c : ℝ}, 0 < a → a < b → b < c →
      sec (averaged μ) b c < sec (averaged μ) a b :=
    fun ha hb hc => integral_order hs mass ha hb hc
  constructor
  · intro he
    have step (n : ℕ) : averaged μ (x (n+1)) ≤ averaged μ (x n) := by
      induction n with
      | zero => exact he
      | succ n ih =>
        have t := no_valley ord (pos n) (up (Nat.lt_succ_self n)) (up (Nat.lt_succ_self (n+1)))
        exact (t.resolve_left (not_lt_of_ge ih)).le
    exact antitone_nat_of_succ_le step
  · intro h
    exact h (by decide : 0 ≤ (1:ℕ))

#print axioms first_test
end MixedPeak

namespace MixedPeak
open Real
noncomputable section

def sample (x : ℝ) := psi (1/16) x + psi 2 x / 80

theorem enclose {x l u : ℝ} (hx : 0 < x) (hu : 0 ≤ u)
    (a : l^16*x < 1) (b : 1 < u^16*x) :
    l < x^(-(1/16:ℝ)) ∧ x^(-(1/16:ℝ)) < u := by
  have e : (x^(-(1/16:ℝ)))^16 = 1/x := by
    rw [← Real.rpow_mul_natCast hx.le,show -(1/16:ℝ)*(↑(16:ℕ)) = -1 by norm_num,
      Real.rpow_neg_one,one_div]
  constructor
  · by_contra! h
    have hc := pow_le_pow_left₀ (by positivity) h 16
    rw [e] at hc
    exact (not_lt_of_ge ((div_le_iff₀ hx).mp hc)) a
  · by_contra! h
    have hc := pow_le_pow_left₀ hu h 16
    rw [e] at hc
    exact (not_lt_of_ge ((le_div_iff₀ hx).mp hc)) b

set_option maxHeartbeats 1500000 in
theorem two_peaks : sample 2 < sample 1 ∧ sample 2 < sample 3 ∧
    sample 4 < sample 5 ∧ sample 6 < sample 5 := by
  have e (x : ℝ) (hx : 0 < x) : sample x =
      x*(x^(-(1/16:ℝ))-(x+1)^(-(1/16:ℝ))) + x*((x^2)⁻¹-((x+1)^2)⁻¹)/80 := by
    unfold sample psi
    rw [Real.rpow_neg hx.le (2:ℝ), Real.rpow_neg (by positivity : 0 ≤ x+1) (2:ℝ),
      Real.rpow_two,Real.rpow_two]
  have h2 := enclose (x:=2) (l:=9576032/10^7) (u:=9576033/10^7) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have h3 := enclose (x:=3) (l:=9336410/10^7) (u:=9336411/10^7) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have h4 := enclose (x:=4) (l:=9170040/10^7) (u:=9170041/10^7) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have h5 := enclose (x:=5) (l:=9043038/10^7) (u:=9043039/10^7) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have h6 := enclose (x:=6) (l:=8940576/10^7) (u:=8940577/10^7) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have h7 := enclose (x:=7) (l:=8854853/10^7) (u:=8854854/10^7) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  rw [e 1 (by norm_num),e 2 (by norm_num),e 3 (by norm_num),e 4 (by norm_num),e 5 (by norm_num),e 6 (by norm_num)]
  norm_num [Real.one_rpow]
  exact ⟨by linarith,by linarith,by linarith,by linarith⟩
#print axioms two_peaks
end
end MixedPeak
```
